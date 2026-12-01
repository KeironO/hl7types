"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: FTS
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class FTS(HL7Segment):
    """FTS - file trailer segment (S2.24.12).

    Attributes
    ----------
    fts_1 : str | None
        FTS.1 - File Batch Count (NM) O S2.24.12.1

    fts_2 : str | None
        FTS.2 - File Trailer Comment (ST) O S2.24.12.2
    """

    segment_id = 'FTS'
    version = '2.3.1'

    fts_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fts_1",
            "file_batch_count",
            "FTS.1",
        ),
        serialization_alias="FTS.1",
        title="File Batch Count",
        description="O | Item #00079 | LEN:10",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fts_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fts_2",
            "file_trailer_comment",
            "FTS.2",
        ),
        serialization_alias="FTS.2",
        title="File Trailer Comment",
        description="O | Item #00080 | LEN:80",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("fts_1", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
