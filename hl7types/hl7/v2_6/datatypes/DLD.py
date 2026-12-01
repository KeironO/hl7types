"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: DLD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Composite

from .CWE import CWE

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class DLD(HL7Composite):
    """Discharge to location and date (S2.A.17).

    Attributes
    ----------
    dld_1 : CWE
        DLD.1 (req) - Discharge to Location (CWE)

    dld_2 : str | None
        DLD.2 (opt) - Effective Date (DTM)
    """

    datatype_id = 'DLD'
    version = '2.6'

    dld_1: CWE = Field(
        validation_alias=AliasChoices(
            "dld_1",
            "discharge_to_location",
            "DLD.1",
        ),
        serialization_alias="DLD.1",
        title="Discharge to Location",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    dld_2: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "dld_2",
            "effective_date",
            "DLD.2",
        ),
        serialization_alias="DLD.2",
        title="Effective Date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dld_2", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
