"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: DIN
Type: Datatype
"""
from __future__ import annotations

import re

from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Composite

from .CWE import CWE

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class DIN(HL7Composite):
    """Date and institution name (S2.A.16).

    Attributes
    ----------
    din_1 : str
        DIN.1 (req) - Date (DTM)

    din_2 : CWE
        DIN.2 (req) - Institution Name (CWE)
    """

    datatype_id = 'DIN'
    version = '2.6'

    din_1: str = Field(
        max_length=24,
        validation_alias=AliasChoices(
            "din_1",
            "date",
            "DIN.1",
        ),
        serialization_alias="DIN.1",
        title="Date",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'DTM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    din_2: CWE = Field(
        validation_alias=AliasChoices(
            "din_2",
            "institution_name",
            "DIN.2",
        ),
        serialization_alias="DIN.2",
        title="Institution Name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    @field_validator("din_1", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
