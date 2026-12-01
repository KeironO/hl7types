"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: BTS
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class BTS(HL7Segment):
    """BTS - batch trailer segment (S2.24.14).

    Attributes
    ----------
    bts_1 : str | None
        BTS.1 - Batch Message Count (ST) O S2.24.14.1

    bts_2 : str | None
        BTS.2 - Batch Comment (ST) O S2.24.14.2

    bts_3 : list[str] | None
        BTS.3 - Batch Totals (NM) O rep S2.24.14.3
    """

    segment_id = 'BTS'
    version = '2.3.1'

    bts_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bts_1",
            "batch_message_count",
            "BTS.1",
        ),
        serialization_alias="BTS.1",
        title="Batch Message Count",
        description="O | Item #00093 | LEN:10",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bts_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bts_2",
            "batch_comment",
            "BTS.2",
        ),
        serialization_alias="BTS.2",
        title="Batch Comment",
        description="O | Item #00090 | LEN:80",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bts_3: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bts_3",
            "batch_totals",
            "BTS.3",
        ),
        serialization_alias="BTS.3",
        title="Batch Totals",
        description="O | Item #00095 | LEN:100",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    @field_validator("bts_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
