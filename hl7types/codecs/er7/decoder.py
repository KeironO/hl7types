from __future__ import annotations

import importlib
import re
import types
import typing
import warnings
from collections.abc import Callable
from functools import lru_cache
from typing import Any, get_type_hints

from annotated_types import MinLen
from pydantic import BaseModel

from hl7types._utils import version_to_module
from hl7types.codecs.encoding import (
    DEFAULT_ENCODING,
    DELIM_DEF,
    EncodingChars,
    encoding_from_segment,
    split_segments,
)
from hl7types.registry import HL7Registry

_UNESCAPE_MAP: dict[str, str] = {
    "F": "|",
    "S": "^",
    "T": "&",
    "R": "~",
    "E": "\\",
}


def _unescape(value: str, enc: EncodingChars) -> str:
    e = re.escape(enc.escape)
    result = re.sub(
        f"{e}([FSTRE]){e}",
        lambda m: _UNESCAPE_MAP.get(m.group(1), m.group(0)),
        value,
    )
    if enc.truncation and result.endswith(enc.truncation):
        result = result.rstrip(enc.truncation)
    return result


def _unwrap(annotation: Any) -> tuple[Any, bool]:
    """Unwrap Optional[List[X]] / Optional[X] / List[X] / X to (inner_type, is_list)."""
    origin = typing.get_origin(annotation)
    args = typing.get_args(annotation)

    if origin is typing.Union or isinstance(annotation, types.UnionType):
        non_none = [a for a in args if a is not type(None)]
        if len(non_none) == 1:
            return _unwrap(non_none[0])
        return annotation, False

    if origin is list:
        inner: Any = args[0] if args else Any
        inner_origin = typing.get_origin(inner)
        inner_args = typing.get_args(inner)
        if inner_origin is typing.Union or isinstance(inner, types.UnionType):
            non_none = [a for a in inner_args if a is not type(None)]
            if non_none:
                inner = non_none[0]
        return inner, True

    return annotation, False


def _is_model(cls: Any) -> bool:
    try:
        return isinstance(cls, type) and issubclass(cls, BaseModel)
    except TypeError:
        return False


def is_segment_cls(cls: Any, registry: HL7Registry | None = None) -> bool:
    if not _is_model(cls):
        return False

    if ".segments." in getattr(cls, "__module__", ""):
        return True

    if registry is not None and registry.get_segment(cls.__name__) is cls:
        return True

    return False


@lru_cache(maxsize=256)
def _reachable_segment_names_standard(model_cls: type[BaseModel]) -> frozenset[str]:
    """Segment names reachable from model_cls using only the standard generated classes."""
    if is_segment_cls(model_cls):
        return frozenset({model_cls.__name__})
    names: set[str] = set()
    try:
        hints = get_type_hints(model_cls)
    except Exception:
        return frozenset()
    for fname in model_cls.model_fields:
        ann = hints.get(fname)
        if ann is None:
            continue
        base_type, _ = _unwrap(ann)
        if _is_model(base_type):
            names |= _reachable_segment_names_standard(base_type)
    return frozenset(names)


def _reachable_segment_names(
    model_cls: type[BaseModel],
    registry: HL7Registry | None = None,
) -> frozenset[str]:
    """Segment names reachable from model_cls, including registry-registered segments."""
    if registry is None:
        return _reachable_segment_names_standard(model_cls)
    if is_segment_cls(model_cls, registry):
        return frozenset({model_cls.__name__})
    names: set[str] = set()
    try:
        hints = get_type_hints(model_cls)
    except Exception:
        return frozenset()
    for fname in model_cls.model_fields:
        ann = hints.get(fname)
        if ann is None:
            continue
        base_type, _ = _unwrap(ann)
        if _is_model(base_type):
            names |= _reachable_segment_names(base_type, registry)
    return frozenset(names)


@lru_cache(maxsize=512)
def _build_pos_map(model_cls: type[BaseModel]) -> dict[int, tuple[str, Any, bool]]:
    hints = get_type_hints(model_cls)
    result: dict[int, tuple[str, Any, bool]] = {}
    for fname, fi in model_cls.model_fields.items():
        alias = fi.serialization_alias
        if not isinstance(alias, str):
            continue
        dot = alias.rfind(".")
        if dot == -1 or not alias[dot + 1 :].isdigit():
            continue
        pos = int(alias[dot + 1 :])
        ann = hints.get(fname)
        if ann is None:
            continue
        base_type, is_list = _unwrap(ann)
        result[pos] = (fname, base_type, is_list)
    return result


def _parse_rep(raw: str, field_type: Any, enc: EncodingChars) -> Any:
    if not raw:
        return None
    if not _is_model(field_type):
        return _unescape(raw, enc)

    components = raw.split(enc.component)
    pm = _build_pos_map(field_type)
    if not pm:
        return None

    result: dict[str, Any] = {}
    for pos, (fname, sub_type, _) in pm.items():
        if pos > len(components):
            continue
        raw_comp = components[pos - 1]
        if not raw_comp:
            continue
        if _is_model(sub_type):
            sub_result = _parse_subcomponents(raw_comp, sub_type, enc)
            if sub_result:
                result[fname] = sub_result
        else:
            result[fname] = _unescape(raw_comp, enc)

    return result or None


def _parse_subcomponents(raw: str, sub_type: type[BaseModel], enc: EncodingChars) -> dict[str, Any]:
    sub_pm = _build_pos_map(sub_type)
    sub_parts = raw.split(enc.subcomponent)
    result: dict[str, Any] = {}
    for spos, (sfname, _, _) in sub_pm.items():
        if spos > len(sub_parts):
            continue
        raw_sub = sub_parts[spos - 1]
        if raw_sub:
            result[sfname] = _unescape(raw_sub, enc)
    return result


def _parse_field(raw: str, base_type: Any, is_list: bool, enc: EncodingChars) -> Any:
    if not raw:
        return None
    if is_list:
        parsed = [_parse_rep(r, base_type, enc) for r in raw.split(enc.repetition) if r]
        keep = [p for p in parsed if p is not None]
        return keep or None
    return _parse_rep(raw, base_type, enc)


def _encoding_for_segment(seg_str: str, seg_name: str, enc: EncodingChars) -> EncodingChars:
    if seg_name not in DELIM_DEF or len(seg_str) <= 3:
        return enc
    if seg_str[3] == enc.field:
        return enc
    return encoding_from_segment(seg_str, fallback=enc) or enc


def _decode_segment_fields(
    tokens: list[str],
    pos_map: dict[int, tuple[str, Any, bool]],
    enc: EncodingChars,
    *,
    delimiter_definition: bool,
) -> dict[str, Any]:
    data: dict[str, Any] = {}
    if delimiter_definition and 1 in pos_map:
        data[pos_map[1][0]] = enc.field

    start = 2 if delimiter_definition else 1
    for i, token in enumerate(tokens[1:], start=start):
        if i not in pos_map:
            continue
        if delimiter_definition and i == 2:
            data[pos_map[2][0]] = token
            continue
        if not token:
            continue
        fname, base_type, is_list = pos_map[i]
        val = _parse_field(token, base_type, is_list, enc)
        if val is not None:
            data[fname] = val
    return data


def _lenient_segment_value(
    seg_cls: type[BaseModel], fname: str, base_type: Any, is_list: bool
) -> Any:
    if not is_list:
        return {} if _is_model(base_type) else ""
    fi = seg_cls.model_fields[fname]
    min_len = next((c.min_length for c in fi.metadata if isinstance(c, MinLen)), 0)
    if min_len < 1:
        return []
    return [{}] if _is_model(base_type) else [""]


def _fill_missing_segment_fields(
    seg_cls: type[BaseModel],
    pos_map: dict[int, tuple[str, Any, bool]],
    data: dict[str, Any],
) -> list[str]:
    skipped: list[str] = []
    for _, (fname, base_type, is_list) in pos_map.items():
        if fname in data or not seg_cls.model_fields[fname].is_required():
            continue
        skipped.append(fname)
        data[fname] = _lenient_segment_value(seg_cls, fname, base_type, is_list)
    return skipped


def _report_diagnostic(message: str, diagnostics: list[str] | None) -> None:
    if diagnostics is not None:
        diagnostics.append(message)
        return
    warnings.warn(message, UserWarning, stacklevel=3)


def _skip_unreachable_segments(
    segs: list[tuple[str, str]],
    idx: int,
    reachable: frozenset[str],
    model_name: str,
    diagnostics: list[str] | None,
) -> int:
    while idx < len(segs) and segs[idx][0] not in reachable:
        _report_diagnostic(
            f"Skipped unknown segment {segs[idx][0]!r} in {model_name}.",
            diagnostics,
        )
        idx += 1
    return idx


def _decode_list_struct(
    segs: list[tuple[str, str]],
    idx: int,
    model_cls: type[BaseModel],
    enc: EncodingChars,
    strict: bool,
    registry: HL7Registry | None,
    reachable: frozenset[str],
    dt_parser: Callable[[str], str] | None,
    dtm_parser: Callable[[str], str] | None,
    diagnostics: list[str] | None,
) -> tuple[int, list[BaseModel]]:
    items: list[BaseModel] = []
    while idx < len(segs):
        idx = _skip_unreachable_segments(segs, idx, reachable, model_cls.__name__, diagnostics)
        if idx >= len(segs):
            break
        new_idx, item = _decode_struct(
            segs,
            idx,
            model_cls,
            enc,
            strict=strict,
            registry=registry,
            _globally_reachable=reachable,
            dt_parser=dt_parser,
            dtm_parser=dtm_parser,
            _diagnostics=diagnostics,
        )
        if item is None:
            break
        items.append(item)
        idx = new_idx
    return idx, items


def _decode_model_fields(
    segs: list[tuple[str, str]],
    idx: int,
    model_cls: type[BaseModel],
    hints: dict[str, Any],
    enc: EncodingChars,
    strict: bool,
    registry: HL7Registry | None,
    reachable: frozenset[str],
    dt_parser: Callable[[str], str] | None,
    dtm_parser: Callable[[str], str] | None,
    diagnostics: list[str] | None,
) -> tuple[int, dict[str, Any]]:
    data: dict[str, Any] = {}
    for fname in model_cls.model_fields:
        idx, value = _decode_model_field(
            segs,
            idx,
            fname,
            hints.get(fname),
            model_cls.__name__,
            enc,
            strict,
            registry,
            reachable,
            dt_parser,
            dtm_parser,
            diagnostics,
        )
        if value is not None:
            data[fname] = value
    return idx, data


def _decode_model_field(
    segs: list[tuple[str, str]],
    idx: int,
    fname: str,
    annotation: Any,
    model_name: str,
    enc: EncodingChars,
    strict: bool,
    registry: HL7Registry | None,
    reachable: frozenset[str],
    dt_parser: Callable[[str], str] | None,
    dtm_parser: Callable[[str], str] | None,
    diagnostics: list[str] | None,
) -> tuple[int, Any]:
    if annotation is None:
        return idx, None
    base_type, is_list = _unwrap(annotation)
    if not _is_model(base_type):
        return idx, None

    idx = _skip_unreachable_segments(segs, idx, reachable, model_name, diagnostics)
    seg_name = base_type.__name__
    resolved_type = (
        registry.get_segment(seg_name) if registry and is_segment_cls(base_type, registry) else None
    ) or base_type
    if is_list:
        idx, items = _decode_list_struct(
            segs,
            idx,
            resolved_type,
            enc,
            strict,
            registry,
            reachable,
            dt_parser,
            dtm_parser,
            diagnostics,
        )
        return idx, items or None

    new_idx, item = _decode_struct(
        segs,
        idx,
        resolved_type,
        enc,
        strict=strict,
        registry=registry,
        _globally_reachable=reachable,
        dt_parser=dt_parser,
        dtm_parser=dtm_parser,
        _diagnostics=diagnostics,
    )
    return (new_idx, item) if item is not None else (idx, None)


def _fill_missing_struct_fields(
    model_cls: type[BaseModel], hints: dict[str, Any], data: dict[str, Any]
) -> list[str]:
    skipped: list[str] = []
    for fname, fi in model_cls.model_fields.items():
        if fname in data or not fi.is_required():
            continue
        ann = hints.get(fname)
        if ann is None:
            continue
        base_type, is_list = _unwrap(ann)
        if not _is_model(base_type):
            continue
        skipped.append(fname)
        data[fname] = [] if is_list else base_type.model_construct()
    return skipped


def decode_er7_segment(
    seg_str: str,
    seg_cls: type[BaseModel],
    enc: EncodingChars = DEFAULT_ENCODING,
    *,
    strict: bool = True,
    dt_parser: Callable[[str], str] | None = None,
    dtm_parser: Callable[[str], str] | None = None,
    _diagnostics: list[str] | None = None,
) -> BaseModel:
    """Decode a single ER7 segment string into a typed segment model.

    Parameters
    ----------
    seg_str : str
        A single ER7 segment string, e.g. ``"MSA|AA|MSG001"``.
    seg_cls : type[BaseModel]
        The segment model class to decode into.
    enc : EncodingChars, optional
        Delimiter characters to use for decoding. For delimiter-definition
        segments (``MSH``, ``FHS``, ``BHS``), the encoding characters are
        read from the segment string itself and override this value. Defaults
        to the standard HL7 encoding characters.
    strict : bool, optional
        If ``True`` (the default), raises ``pydantic.ValidationError`` when
        required fields are absent. If ``False``, missing required fields are
        filled with empty placeholder values and a ``UserWarning`` is emitted.
    dt_parser : Callable[[str], str], optional
        Fallback parser for non-standard date strings in pre-v2.5 ``TS.1``
        fields (XSD base type ``ST``). Called only when the value fails the
        standard HL7 DT regex. The callable receives the raw string and must
        return a valid HL7 DT string (e.g. ``"20261101"``), or raise any
        exception to signal failure. On success a
        :class:`~hl7types.NonStandardDateWarning` is emitted. Defaults to
        ``None`` (strict HL7 validation only).
    dtm_parser : Callable[[str], str], optional
        Fallback parser for non-standard datetime strings in v2.5+ ``TS.1``
        fields (XSD base type ``DTM``). Behaves identically to ``dt_parser``
        but for the DTM format. Defaults to ``None``.

    Returns
    -------
    BaseModel
        A validated instance of ``seg_cls``.

    Raises
    ------
    pydantic.ValidationError
        If ``strict=True`` and required fields are missing, or if any field
        value fails format validation, or if a fallback parser raises.

    Notes
    -----
    **Lenient mode:** When ``strict=False``, missing required fields are
    filled with placeholder values (empty strings or empty dicts). The
    resulting segment instance is intentionally partially invalid; callers
    must not re-encode or serialise it without first populating missing fields.

    **Fallback parsers:** ``dt_parser`` and ``dtm_parser`` are independent of
    ``strict``. They apply only to ``TS.1`` date/datetime fields that fail the
    standard HL7 regex; all other validation is unaffected.

    Examples
    --------
    >>> from hl7types.hl7.v2_5_1.segments import MSA
    >>> from hl7types.codecs.er7.decoder import decode_er7_segment
    >>> seg = decode_er7_segment("MSA|AA|MSG001", MSA)
    >>> seg.msa_1
    'AA'
    """
    seg_name = seg_cls.__name__
    enc = _encoding_for_segment(seg_str, seg_name, enc)

    tokens = seg_str.split(enc.field)
    pm = _build_pos_map(seg_cls)
    data = _decode_segment_fields(tokens, pm, enc, delimiter_definition=seg_name in DELIM_DEF)

    if not strict:
        # Real-world messages routinely omit fields that the XSD marks as required.
        # Inject safe empty defaults so model_validate doesn't raise on missing keys:
        # composite fields get an empty dict (all their sub-fields are optional so
        # Pydantic constructs a zero-value instance), lists get [], scalars get "".
        skipped_fields = _fill_missing_segment_fields(seg_cls, pm, data)

        if skipped_fields:
            msg = (
                f"Lenient ER7 decoding skipped missing required field(s) "
                f"on segment {seg_name}: {', '.join(skipped_fields)}. "
                "Placeholder values were injected because strict=False."
            )
            _report_diagnostic(msg, _diagnostics)

    context: dict[str, Any] | None = None
    if dt_parser is not None or dtm_parser is not None:
        context = {"dt_parser": dt_parser, "dtm_parser": dtm_parser}
    return seg_cls.model_validate(data, context=context)


def _decode_struct(
    segs: list[tuple[str, str]],
    idx: int,
    model_cls: type[BaseModel],
    enc: EncodingChars,
    *,
    strict: bool = True,
    registry: HL7Registry | None = None,
    _globally_reachable: frozenset[str] | None = None,
    dt_parser: Callable[[str], str] | None = None,
    dtm_parser: Callable[[str], str] | None = None,
    _diagnostics: list[str] | None = None,
) -> tuple[int, BaseModel | None]:
    if is_segment_cls(model_cls, registry):
        if idx >= len(segs) or segs[idx][0] != model_cls.__name__:
            return idx, None
        return idx + 1, decode_er7_segment(
            segs[idx][1],
            model_cls,
            enc,
            strict=strict,
            dt_parser=dt_parser,
            dtm_parser=dtm_parser,
            _diagnostics=_diagnostics,
        )

    hints = get_type_hints(model_cls)
    data: dict[str, Any] = {}

    # The reachable set is computed once at the message root and threaded down.
    # Using the root set (rather than the current sub-group's set) means segments
    # that belong to sibling groups are never mistakenly drained.
    if _globally_reachable is None:
        _globally_reachable = _reachable_segment_names(model_cls, registry)

    idx, data = _decode_model_fields(
        segs,
        idx,
        model_cls,
        hints,
        enc,
        strict,
        registry,
        _globally_reachable,
        dt_parser,
        dtm_parser,
        _diagnostics,
    )

    if not data:
        return idx, None

    if not strict:
        # A required segment or group may be absent from the wire (sender omitted it).
        # model_validate would raise on a missing required key, so we inject a
        # model_construct() placeholder, a bare instance with no field validation
        # for any required model-type field that wasn't found in the segment stream.
        # Scalar required fields on message/group models are not handled here because
        # those are owned by segments, which are covered in decode_er7_segment above.
        skipped_fields = _fill_missing_struct_fields(model_cls, hints, data)

        if skipped_fields:
            msg = (
                f"Lenient ER7 decoding skipped missing required segment/group "
                f"field(s) on {model_cls.__name__}: {', '.join(skipped_fields)}. "
                "Placeholder values were injected because strict=False."
            )
            _report_diagnostic(msg, _diagnostics)

    context: dict[str, Any] | None = None
    if dt_parser is not None or dtm_parser is not None:
        context = {"dt_parser": dt_parser, "dtm_parser": dtm_parser}
    return idx, model_cls.model_validate(data, context=context)


def _seg_name(seg_str: str, field_sep: str = "|") -> str:
    idx = seg_str.find(field_sep)
    return seg_str[:idx] if idx != -1 else seg_str


def _message_structure(msh9: str, comp_sep: str) -> str:
    parts = msh9.split(comp_sep)
    if len(parts) >= 3 and parts[2]:
        return parts[2]
    if len(parts) >= 2 and parts[0] and parts[1]:
        return f"{parts[0]}_{parts[1]}"
    return parts[0]


def _load_message_class(version: str, structure: str) -> type[BaseModel]:
    mod_name = version_to_module(version)
    try:
        module = importlib.import_module(f"hl7types.hl7.{mod_name}.messages.{structure}")
        return getattr(module, structure)
    except (ModuleNotFoundError, AttributeError) as exc:
        raise ValueError(
            f"Unknown message structure {structure!r} for HL7 version {version!r}"
        ) from exc


def _message_details(msh_str: str) -> tuple[str, str, str]:
    if len(msh_str) < 4:
        raise ValueError(f"MSH segment too short to contain a field separator: {msh_str!r}")
    tokens = msh_str.split(msh_str[3])
    msh2 = tokens[1] if len(tokens) > 1 else ""
    msh12 = tokens[11] if len(tokens) > 11 else ""
    enc = EncodingChars.from_msh2(msh2, msh12 or None) if msh2 else DEFAULT_ENCODING
    msh9 = tokens[8] if len(tokens) > 8 else ""
    if not msh9:
        raise ValueError("MSH.9 is empty. Unable to auto-detect message type")
    if not msh12:
        raise ValueError("MSH.12 is empty. Unable to auto-detect HL7 version")
    return msh9, msh12, enc.component


def _resolve_msg_cls(
    seg_strings: list[str],
    registry: HL7Registry | None = None,
) -> type[BaseModel]:
    msh_str = next(
        (s for s in seg_strings if s[:3] == "MSH"),
        None,
    )
    if not msh_str:
        raise ValueError("No MSH segment found, cannot auto-detect message type")

    msh9, msh12, comp_sep = _message_details(msh_str)
    structure = _message_structure(msh9, comp_sep)
    version = msh12.split(comp_sep)[0]

    if registry:
        cls = registry.get_message(version, structure)
        if cls is not None:
            return cls

    return _load_message_class(version, structure)


def decode_er7(
    wire: str,
    msg_cls: type[BaseModel] | None = None,
    segment_separator: str = "\r",
    *,
    strict: bool = True,
    registry: HL7Registry | None = None,
    dt_parser: Callable[[str], str] | None = None,
    dtm_parser: Callable[[str], str] | None = None,
) -> BaseModel:
    """Decode an ER7 wire string into a typed message model.

    When ``msg_cls`` is not provided, the message class is resolved
    automatically from ``MSH.9`` (message type) and ``MSH.12`` (version) in
    the wire string. Encoding characters are read from the delimiter-definition
    segment in the wire and applied consistently throughout decoding.

    Parameters
    ----------
    wire : str
        A complete ER7-encoded message string with segments separated by
        ``segment_separator``.
    msg_cls : type[BaseModel], optional
        The message model class to decode into. If ``None``, the class is
        resolved dynamically from ``MSH.9`` and ``MSH.12``.
    segment_separator : str, optional
        Character used to split segments. Defaults to ``"\\r"``.
    strict : bool, optional
        If ``True``, raises ``pydantic.ValidationError`` when required fields
        or segments are absent. If ``False``, missing required fields are
        filled with empty placeholder values and a ``UserWarning`` is emitted.
        Defaults to ``True``.
    registry : HL7Registry, optional
        Registry of custom segment and message classes. Consulted when the
        decoder encounters a segment or message type not present in the
        generated specification models.
    dt_parser : Callable[[str], str], optional
        Fallback parser for non-standard date strings in pre-v2.5 ``TS.1``
        fields. See :func:`decode_er7_segment` for full semantics.
    dtm_parser : Callable[[str], str], optional
        Fallback parser for non-standard datetime strings in v2.5+ ``TS.1``
        fields. See :func:`decode_er7_segment` for full semantics.

    Returns
    -------
    BaseModel
        A validated instance of the resolved or provided message class.

    Raises
    ------
    ValueError
        If the wire string is empty, no MSH segment is found, or the message
        type or version cannot be resolved to a known model class.
    pydantic.ValidationError
        If ``strict=True`` and required fields or segments are missing, if any
        field value fails format validation, or if a fallback parser raises.

    Notes
    -----
    **DoS boundaries:** ER7 decoding is string-split based and imposes no
    maximum message size or segment count. Callers that accept wire input from
    untrusted sources should enforce size limits before calling this function
    (e.g. ``if len(wire) > MAX_BYTES: raise ValueError``).

    **Lenient mode:** When ``strict=False``, missing required fields and
    segments are filled with placeholder values (empty strings, empty dicts,
    or bare ``model_construct()`` instances). The resulting objects are
    intentionally partially invalid and must not be round-tripped through
    :func:`hl7types.encode_er7` or serialised to XML without first populating
    the missing fields.

    Examples
    --------
    >>> from hl7types import decode_er7
    >>> wire = "MSH|^~\\\\&|SEND||RECV||20260101||ACK|001|P|2.5.1\\rMSA|AA|001"
    >>> msg = decode_er7(wire)
    >>> msg.MSA.msa_1
    'AA'
    """
    seg_strings = split_segments(wire, segment_separator)
    return decode_er7_from_segments(
        seg_strings,
        msg_cls,
        strict=strict,
        registry=registry,
        dt_parser=dt_parser,
        dtm_parser=dtm_parser,
    )


def decode_er7_from_segments(
    seg_strings: list[str],
    msg_cls: type[BaseModel] | None,
    *,
    strict: bool = True,
    registry: HL7Registry | None = None,
    dt_parser: Callable[[str], str] | None = None,
    dtm_parser: Callable[[str], str] | None = None,
    _diagnostics: list[str] | None = None,
) -> BaseModel:
    """Decode pre-split ER7 segment strings into a typed message model.

    This is the segment-split-free core of :func:`decode_er7`. It accepts the
    list of segment strings already produced by :func:`split_segments` (or
    retained verbatim by a :class:`~hl7types.codecs.er7.generic.GenericMessage`)
    and performs message-class resolution, encoding-character detection, and
    structural decoding. Splitting the wire once and sharing the result avoids
    re-parsing when a caller already has the segment strings.
    """
    if not seg_strings:
        raise ValueError("Empty wire string")

    if msg_cls is None:
        msg_cls = _resolve_msg_cls(seg_strings, registry=registry)

    enc = DEFAULT_ENCODING
    for ss in seg_strings:
        if ss[:3] in DELIM_DEF and len(ss) > 3:
            field_sep = ss[3]
            tokens = ss.split(field_sep)
            msh12 = tokens[11] if len(tokens) > 11 else ""
            detected = encoding_from_segment(ss, hl7_version=msh12 or None)
            if detected is not None:
                enc = detected
            break

    segs = [(_seg_name(ss, enc.field), ss) for ss in seg_strings]
    _, result = _decode_struct(
        segs,
        0,
        msg_cls,
        enc,
        strict=strict,
        registry=registry,
        dt_parser=dt_parser,
        dtm_parser=dtm_parser,
        _diagnostics=_diagnostics,
    )
    if result is None:
        raise ValueError(f"Could not decode wire string as {msg_cls.__name__}")
    return result
