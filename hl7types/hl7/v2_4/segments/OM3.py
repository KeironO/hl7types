"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: OM3
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class OM3(HL7Segment):
    """Categorical Service/Test/Observation (S8.8.5).

    Attributes
    ----------
    om3_1 : str | None
        OM3.1 - Sequence Number - Test/ Observation Master File (NM) O S8.8.9.1

    om3_2 : CE | None
        OM3.2 - Preferred Coding System (CE) O S8.8.5.2 | 9999 - for unknown CE data elements

    om3_3 : CE | None
        OM3.3 - Valid Coded "Answers" (CE) O S8.8.5.3 | 9999 - for unknown CE data elements

    om3_4 : list[CE] | None
        OM3.4 - Normal Text/Codes for Categorical Observations (CE) O rep S8.8.5.4 | 9999 - for unknown CE data elements

    om3_5 : CE | None
        OM3.5 - Abnormal Text/Codes for Categorical Observations (CE) O S8.8.5.5 | 9999 - for unknown CE data elements

    om3_6 : CE | None
        OM3.6 - Critical Text/Codes for Categorical Observations (CE) O S8.8.5.6 | 9999 - for unknown CE data elements

    om3_7 : str | None
        OM3.7 - Value Type (ID) O S8.8.5.7 | 0125 - Value type
    """

    segment_id = 'OM3'
    version = '2.4'

    om3_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_1",
            "sequence_number_test_observation_master_file",
            "OM3.1",
        ),
        serialization_alias="OM3.1",
        title="Sequence Number - Test/ Observation Master File",
        description="O | Item #00586 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_2",
            "preferred_coding_system",
            "OM3.2",
        ),
        serialization_alias="OM3.2",
        title="Preferred Coding System",
        description=(
            "O | Item #00636 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_3",
            "valid_coded_answers",
            "OM3.3",
        ),
        serialization_alias="OM3.3",
        title="Valid Coded \"Answers\"",
        description=(
            "O | Item #00637 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_4: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_4",
            "normal_text_codes_for_categorical_observations",
            "OM3.4",
        ),
        serialization_alias="OM3.4",
        title="Normal Text/Codes for Categorical Observations",
        description=(
            "O | Item #00638 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    om3_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_5",
            "abnormal_text_codes_for_categorical_observations",
            "OM3.5",
        ),
        serialization_alias="OM3.5",
        title="Abnormal Text/Codes for Categorical Observations",
        description=(
            "O | Item #00639 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_6",
            "critical_text_codes_for_categorical_observations",
            "OM3.6",
        ),
        serialization_alias="OM3.6",
        title="Critical Text/Codes for Categorical Observations",
        description=(
            "O | Item #00640 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_7",
            "value_type",
            "OM3.7",
        ),
        serialization_alias="OM3.7",
        title="Value Type",
        description="O | Item #00570 | Table 0125 - Value type | LEN:2",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("om3_1", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
