"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: DR
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Composite

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class DR(HL7Composite):
    """Date/time range (S2.A.20).

    Attributes
    ----------
    dr_1 : str | None
        DR.1 (opt) - Range Start Date/Time (DTM)

    dr_2 : str | None
        DR.2 (opt) - Range End Date/Time (DTM)
    """

    datatype_id = 'DR'
    version = '2.6'

    dr_1: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "dr_1",
            "range_start_date_time",
            "DR.1",
        ),
        serialization_alias="DR.1",
        title="Range Start Date/Time",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dr_2: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "dr_2",
            "range_end_date_time",
            "DR.2",
        ),
        serialization_alias="DR.2",
        title="Range End Date/Time",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dr_1", "dr_2", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
