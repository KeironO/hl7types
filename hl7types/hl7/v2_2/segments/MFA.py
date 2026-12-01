"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: MFA
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TS import TS


class MFA(HL7Segment):
    """MASTER FILE ACKNOWLEDGEMENT (S8.4.3).

    Attributes
    ----------
    mfa_1 : str
        MFA.1 - Record-level event code (ID) R S8.4.3.1 | 0180 - REcord Level Event Code

    mfa_2 : str | None
        MFA.2 - MFN control ID (ST) C S8.4.3.2

    mfa_3 : TS | None
        MFA.3 - Event completion date / time (TS) C S8.4.3.3

    mfa_4 : CE
        MFA.4 - Error return code and/or text (CE) R S8.4.3.4 | 0181 - MFN Recode-Level Error Return

    mfa_5 : list[CE]
        MFA.5 - Primary key value (CE) R rep S8.4.2.4
    """

    segment_id = 'MFA'
    version = '2.2'

    mfa_1: str = Field(
        validation_alias=AliasChoices(
            "mfa_1",
            "record_level_event_code",
            "MFA.1",
        ),
        serialization_alias="MFA.1",
        title="Record-level event code",
        description=(
            "R | Item #00664 | Table 0180 - REcord Level Event Code | LEN:3"
        ),
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    mfa_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mfa_2",
            "mfn_control_id",
            "MFA.2",
        ),
        serialization_alias="MFA.2",
        title="MFN control ID",
        description="C | Item #00665 | LEN:20",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mfa_3: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mfa_3",
            "event_completion_date_time",
            "MFA.3",
        ),
        serialization_alias="MFA.3",
        title="Event completion date / time",
        description="C | Item #00668",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mfa_4: CE = Field(
        validation_alias=AliasChoices(
            "mfa_4",
            "error_return_code_and_or_text",
            "MFA.4",
        ),
        serialization_alias="MFA.4",
        title="Error return code and/or text",
        description=(
            "R | Item #00669 | Table 0181 - MFN Recode-Level Error Return"
        ),
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    mfa_5: List[CE] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "mfa_5",
            "primary_key_value",
            "MFA.5",
        ),
        serialization_alias="MFA.5",
        title="Primary key value",
        description="R | Item #00667",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
