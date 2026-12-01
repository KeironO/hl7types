"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: DTN
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class DTN(HL7Composite):
    """Day type and number (S6.5.8.11).

    Attributes
    ----------
    dtn_1 : str | None
        DTN.1 (opt) - day type (IS)

    dtn_2 : str | None
        DTN.2 (opt) - number of days (NM)
    """

    datatype_id = 'DTN'
    version = '2.4'

    dtn_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dtn_1",
            "day_type",
            "DTN.1",
        ),
        serialization_alias="DTN.1",
        title="day type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dtn_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dtn_2",
            "number_of_days",
            "DTN.2",
        ),
        serialization_alias="DTN.2",
        title="number of days",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dtn_2", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
