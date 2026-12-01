"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: SGH
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

_RE_SI = re.compile(r'\d*')


class SGH(HL7Segment):
    """Segment Group Header (S2.14.13).

    Attributes
    ----------
    sgh_1 : str
        SGH.1 - Set ID - SGH (SI) R S2.14.13.1

    sgh_2 : str | None
        SGH.2 - Segment Group Name (ST) O S2.14.13.2
    """

    segment_id = 'SGH'
    version = '2.8.2'

    sgh_1: str = Field(
        validation_alias=AliasChoices(
            "sgh_1",
            "set_id_sgh",
            "SGH.1",
        ),
        serialization_alias="SGH.1",
        title="Set ID - SGH",
        description="R | Item #03389 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    sgh_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sgh_2",
            "segment_group_name",
            "SGH.2",
        ),
        serialization_alias="SGH.2",
        title="Segment Group Name",
        description="O | Item #03390",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("sgh_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    model_config = ConfigDict(populate_by_name=True)
