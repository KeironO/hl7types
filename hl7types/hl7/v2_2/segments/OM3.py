"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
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
    """CATEGORICAL TEST/OBSERVATION (S7.6.6).

    Attributes
    ----------
    om3_1 : str | None
        OM3.1 - Segment Type ID (ST) NA S7.6.9.1

    om3_2 : str | None
        OM3.2 - Sequence Number - Test/ Observation Master File (NM) NA S7.6.9.2

    om3_3 : str | None
        OM3.3 - Preferred Coding System (ID) NA S7.6.6.3

    om3_4 : list[CE] | None
        OM3.4 - Valid coded answers (CE) NA rep S7.6.6.4

    om3_5 : list[CE] | None
        OM3.5 - Normal test codes for categorical observations (CE) NA rep S7.6.6.5

    om3_6 : CE | None
        OM3.6 - Abnormal test codes for categorical observations (CE) NA S7.6.6.6

    om3_7 : CE | None
        OM3.7 - Critical test codes for categorical observations (CE) NA S7.6.6.7

    om3_8 : str | None
        OM3.8 - Data Type (ID) NA S7.6.6.8
    """

    segment_id = 'OM3'
    version = '2.2'

    om3_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_1",
            "segment_type_id",
            "OM3.1",
        ),
        serialization_alias="OM3.1",
        title="Segment Type ID",
        description="NA | Item #00585 | LEN:3",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_2",
            "sequence_number_test_observation_master_file",
            "OM3.2",
        ),
        serialization_alias="OM3.2",
        title="Sequence Number - Test/ Observation Master File",
        description="NA | Item #00586 | LEN:4",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_3",
            "preferred_coding_system",
            "OM3.3",
        ),
        serialization_alias="OM3.3",
        title="Preferred Coding System",
        description="NA | Item #00636 | LEN:5",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_4: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_4",
            "valid_coded_answers",
            "OM3.4",
        ),
        serialization_alias="OM3.4",
        title="Valid coded answers",
        description="NA | Item #00637",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    om3_5: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_5",
            "normal_test_codes_for_categorical_observations",
            "OM3.5",
        ),
        serialization_alias="OM3.5",
        title="Normal test codes for categorical observations",
        description="NA | Item #00638",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    om3_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_6",
            "abnormal_test_codes_for_categorical_observations",
            "OM3.6",
        ),
        serialization_alias="OM3.6",
        title="Abnormal test codes for categorical observations",
        description="NA | Item #00639",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_7: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_7",
            "critical_test_codes_for_categorical_observations",
            "OM3.7",
        ),
        serialization_alias="OM3.7",
        title="Critical test codes for categorical observations",
        description="NA | Item #00640",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om3_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om3_8",
            "data_type",
            "OM3.8",
        ),
        serialization_alias="OM3.8",
        title="Data Type",
        description="NA | Item #00641 | LEN:2",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("om3_2", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
