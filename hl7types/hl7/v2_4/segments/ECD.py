"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ECD
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TQ import TQ

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class ECD(HL7Segment):
    """Equipment Command (S13.4.5).

    Attributes
    ----------
    ecd_1 : str
        ECD.1 - Reference Command Number (NM) R S13.4.5.1

    ecd_2 : CE
        ECD.2 - Remote Control Command (CE) R S13.4.5.2 | 0368 - Remote control command

    ecd_3 : str | None
        ECD.3 - Response Required (ID) O S13.4.5.3 | 0136 - Yes/no indicator

    ecd_4 : TQ | None
        ECD.4 - Requested Completion Time (TQ) O S13.4.5.4

    ecd_5 : list[str] | None
        ECD.5 - Parameters (ST) O rep S13.4.5.5
    """

    segment_id = 'ECD'
    version = '2.4'

    ecd_1: str = Field(
        validation_alias=AliasChoices(
            "ecd_1",
            "reference_command_number",
            "ECD.1",
        ),
        serialization_alias="ECD.1",
        title="Reference Command Number",
        description="R | Item #01390 | LEN:20",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    ecd_2: CE = Field(
        validation_alias=AliasChoices(
            "ecd_2",
            "remote_control_command",
            "ECD.2",
        ),
        serialization_alias="ECD.2",
        title="Remote Control Command",
        description="R | Item #01391 | Table 0368 - Remote control command",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    ecd_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ecd_3",
            "response_required",
            "ECD.3",
        ),
        serialization_alias="ECD.3",
        title="Response Required",
        description="O | Item #01392 | Table 0136 - Yes/no indicator | LEN:80",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ecd_4: Optional[TQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ecd_4",
            "requested_completion_time",
            "ECD.4",
        ),
        serialization_alias="ECD.4",
        title="Requested Completion Time",
        description="O | Item #01393",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'TQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ecd_5: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ecd_5",
            "parameters",
            "ECD.5",
        ),
        serialization_alias="ECD.5",
        title="Parameters",
        description="O | Item #01394 | LEN:65536",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    @field_validator("ecd_1", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
