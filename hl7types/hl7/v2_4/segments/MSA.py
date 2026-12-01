"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: MSA
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class MSA(HL7Segment):
    """Message Acknowledgment (S2.16.8).

    Attributes
    ----------
    msa_1 : str
        MSA.1 - Acknowledgement Code (ID) R S2.16.8.1 | 0008 - Acknowledgment code

    msa_2 : str
        MSA.2 - Message Control ID (ST) R S2.16.9.10

    msa_3 : str | None
        MSA.3 - Text Message (ST) O S2.16.8.3

    msa_4 : str | None
        MSA.4 - Expected Sequence Number (NM) O S2.16.8.4

    msa_5 : str | None
        MSA.5 - Delayed Acknowledgment Type (ID) O S2.16.8.5 | 0102 - Delayed acknowledgment type

    msa_6 : CE | None
        MSA.6 - Error Condition (CE) O S2.16.8.6 | 0357 - Message error condition codes
    """

    segment_id = 'MSA'
    version = '2.4'

    msa_1: str = Field(
        validation_alias=AliasChoices(
            "msa_1",
            "acknowledgement_code",
            "MSA.1",
        ),
        serialization_alias="MSA.1",
        title="Acknowledgement Code",
        description=(
            "R | Item #00018 | Table 0008 - Acknowledgment code | LEN:2"
        ),
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msa_2: str = Field(
        validation_alias=AliasChoices(
            "msa_2",
            "message_control_id",
            "MSA.2",
        ),
        serialization_alias="MSA.2",
        title="Message Control ID",
        description="R | Item #00010 | LEN:20",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msa_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msa_3",
            "text_message",
            "MSA.3",
        ),
        serialization_alias="MSA.3",
        title="Text Message",
        description="O | Item #00020 | LEN:80",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msa_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msa_4",
            "expected_sequence_number",
            "MSA.4",
        ),
        serialization_alias="MSA.4",
        title="Expected Sequence Number",
        description="O | Item #00021 | LEN:15",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msa_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msa_5",
            "delayed_acknowledgment_type",
            "MSA.5",
        ),
        serialization_alias="MSA.5",
        title="Delayed Acknowledgment Type",
        description=(
            "O | Item #00022 | Table 0102 - Delayed acknowledgment type | LEN:1"
        ),
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msa_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msa_6",
            "error_condition",
            "MSA.6",
        ),
        serialization_alias="MSA.6",
        title="Error Condition",
        description=(
            "O | Item #00023 | Table 0357 - Message error condition codes"
        ),
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("msa_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
