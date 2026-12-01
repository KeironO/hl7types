"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: NTE
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

_RE_SI = re.compile(r'\d*')


class NTE(HL7Segment):
    """NOTES AND COMMENTS (S2.5.9).

    Attributes
    ----------
    nte_1 : str | None
        NTE.1 - SET ID - NOTES AND COMMENTS (SI) O S2-49

    nte_2 : str | None
        NTE.2 - SOURCE OF COMMENT (ID) O | 0105 - SOURCE OF COMMENT

    nte_3 : list[str]
        NTE.3 - COMMENT (TX) R rep
    """

    segment_id = 'NTE'
    version = '2.1'

    nte_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nte_1",
            "set_id_notes_and_comments",
            "NTE.1",
        ),
        serialization_alias="NTE.1",
        title="SET ID - NOTES AND COMMENTS",
        description="O | Item #00573 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nte_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nte_2",
            "source_of_comment",
            "NTE.2",
        ),
        serialization_alias="NTE.2",
        title="SOURCE OF COMMENT",
        description="O | Item #00574 | Table 0105 - SOURCE OF COMMENT | LEN:8",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nte_3: List[str] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "nte_3",
            "comment",
            "NTE.3",
        ),
        serialization_alias="NTE.3",
        title="COMMENT",
        description="R | Item #00575",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    @field_validator("nte_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    model_config = ConfigDict(populate_by_name=True)
