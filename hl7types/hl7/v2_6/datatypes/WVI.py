"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: WVI
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class WVI(HL7Composite):
    """Channel identifier (S2.A.83).

    Attributes
    ----------
    wvi_1 : str
        WVI.1 (req) - Channel Number (NM)

    wvi_2 : str | None
        WVI.2 (opt) - Channel Name (ST)
    """

    datatype_id = 'WVI'
    version = '2.6'

    wvi_1: str = Field(
        max_length=4,
        validation_alias=AliasChoices(
            "wvi_1",
            "channel_number",
            "WVI.1",
        ),
        serialization_alias="WVI.1",
        title="Channel Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    wvi_2: Optional[str] = Field(
        default=None,
        max_length=17,
        validation_alias=AliasChoices(
            "wvi_2",
            "channel_name",
            "WVI.2",
        ),
        serialization_alias="WVI.2",
        title="Channel Name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("wvi_1", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
