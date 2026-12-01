"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_OCD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CE import CE

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class CM_OCD(HL7Composite):
    """Occurence.

    Attributes
    ----------
    cm_ocd_1 : CE | None
        CM_OCD.1 (opt) - occurrence code (CE)

    cm_ocd_2 : str | None
        CM_OCD.2 (opt) - occurrence date (DT)
    """

    datatype_id = 'CM_OCD'
    version = '2.3'

    cm_ocd_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_ocd_1",
            "occurrence_code",
            "CM_OCD.1",
        ),
        serialization_alias="CM_OCD.1",
        title="occurrence code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_ocd_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_ocd_2",
            "occurrence_date",
            "CM_OCD.2",
        ),
        serialization_alias="CM_OCD.2",
        title="occurrence date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_ocd_2", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
