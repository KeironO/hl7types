"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: PKG
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.CNE import CNE
from ..datatypes.CP import CP
from ..datatypes.CWE import CWE

_RE_SI = re.compile(r'\d*')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')
_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class PKG(HL7Segment):
    """Item Packaging (S17.4.5).

    Attributes
    ----------
    pkg_1 : str
        PKG.1 - Set Id - PKG (SI) R S17.4.5.1

    pkg_2 : CWE | None
        PKG.2 - Packaging Units (CWE) O S17.4.5.2 | 0818 - Package

    pkg_3 : CNE | None
        PKG.3 - Default Order Unit Of Measure Indicator (CNE) O S17.4.5.3 | 0532 - Expanded Yes/no Indicator

    pkg_4 : str | None
        PKG.4 - Package Quantity (NM) O S17.4.5.4

    pkg_5 : CP | None
        PKG.5 - Price (CP) O S17.4.5.5

    pkg_6 : CP | None
        PKG.6 - Future Item Price (CP) O S17.4.5.6

    pkg_7 : str | None
        PKG.7 - Future Item Price Effective Date (DTM) O S17.4.5.7

    pkg_8 : CWE | None
        PKG.8 - Global Trade Item Number (CWE) O S17.4.5.8
    """

    segment_id = 'PKG'
    version = '2.8.2'

    pkg_1: str = Field(
        validation_alias=AliasChoices(
            "pkg_1",
            "set_id_pkg",
            "PKG.1",
        ),
        serialization_alias="PKG.1",
        title="Set Id - PKG",
        description="R | Item #02221 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pkg_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pkg_2",
            "packaging_units",
            "PKG.2",
        ),
        serialization_alias="PKG.2",
        title="Packaging Units",
        description="O | Item #02222 | Table 0818 - Package",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pkg_3: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pkg_3",
            "default_order_unit_of_measure_indicator",
            "PKG.3",
        ),
        serialization_alias="PKG.3",
        title="Default Order Unit Of Measure Indicator",
        description="O | Item #02223 | Table 0532 - Expanded Yes/no Indicator",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pkg_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pkg_4",
            "package_quantity",
            "PKG.4",
        ),
        serialization_alias="PKG.4",
        title="Package Quantity",
        description="O | Item #02224",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pkg_5: Optional[CP] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pkg_5",
            "price",
            "PKG.5",
        ),
        serialization_alias="PKG.5",
        title="Price",
        description="O | Item #02225",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CP', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pkg_6: Optional[CP] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pkg_6",
            "future_item_price",
            "PKG.6",
        ),
        serialization_alias="PKG.6",
        title="Future Item Price",
        description="O | Item #02226",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CP', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pkg_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pkg_7",
            "future_item_price_effective_date",
            "PKG.7",
        ),
        serialization_alias="PKG.7",
        title="Future Item Price Effective Date",
        description="O | Item #02227",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pkg_8: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pkg_8",
            "global_trade_item_number",
            "PKG.8",
        ),
        serialization_alias="PKG.8",
        title="Global Trade Item Number",
        description="O | Item #03307",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("pkg_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    @field_validator("pkg_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    @field_validator("pkg_7", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
