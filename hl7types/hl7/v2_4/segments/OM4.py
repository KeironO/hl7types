"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: OM4
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CQ import CQ

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class OM4(HL7Segment):
    """Observations that Require Specimens (S8.8.6).

    Attributes
    ----------
    om4_1 : str | None
        OM4.1 - Sequence Number - Test/ Observation Master File (NM) O S8.8.9.1

    om4_2 : str | None
        OM4.2 - Derived Specimen (ID) O S8.8.6.2 | 0170 - Derived specimen

    om4_3 : str | None
        OM4.3 - Container Description (TX) O S8.8.6.3

    om4_4 : str | None
        OM4.4 - Container Volume (NM) O S13.4.3.21

    om4_5 : CE | None
        OM4.5 - Container Units (CE) O S8.8.6.5 | 9999 - for unknown CE data elements

    om4_6 : CE | None
        OM4.6 - Specimen (CE) O S8.8.6.6 | 9999 - for unknown CE data elements

    om4_7 : CE | None
        OM4.7 - Additive (CE) O S13.4.3.27 | 0371 - Additive

    om4_8 : str | None
        OM4.8 - Preparation (TX) O S8.8.6.8

    om4_9 : str | None
        OM4.9 - Special Handling Requirements (TX) O S8.8.6.9

    om4_10 : CQ | None
        OM4.10 - Normal Collection Volume (CQ) O S8.8.6.10

    om4_11 : CQ | None
        OM4.11 - Minimum Collection Volume (CQ) O S8.8.6.11

    om4_12 : str | None
        OM4.12 - Specimen Requirements (TX) O S8.8.6.12

    om4_13 : list[str] | None
        OM4.13 - Specimen Priorities (ID) O rep S8.8.6.13 | 0027 - Priority

    om4_14 : CQ | None
        OM4.14 - Specimen Retention Time (CQ) O S8.8.6.14
    """

    segment_id = 'OM4'
    version = '2.4'

    om4_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_1",
            "sequence_number_test_observation_master_file",
            "OM4.1",
        ),
        serialization_alias="OM4.1",
        title="Sequence Number - Test/ Observation Master File",
        description="O | Item #00586 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_2",
            "derived_specimen",
            "OM4.2",
        ),
        serialization_alias="OM4.2",
        title="Derived Specimen",
        description="O | Item #00642 | Table 0170 - Derived specimen | LEN:1",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_3",
            "container_description",
            "OM4.3",
        ),
        serialization_alias="OM4.3",
        title="Container Description",
        description="O | Item #00643",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_4",
            "container_volume",
            "OM4.4",
        ),
        serialization_alias="OM4.4",
        title="Container Volume",
        description="O | Item #00644 | LEN:20",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_5",
            "container_units",
            "OM4.5",
        ),
        serialization_alias="OM4.5",
        title="Container Units",
        description=(
            "O | Item #00645 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_6",
            "specimen",
            "OM4.6",
        ),
        serialization_alias="OM4.6",
        title="Specimen",
        description=(
            "O | Item #00646 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_7: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_7",
            "additive",
            "OM4.7",
        ),
        serialization_alias="OM4.7",
        title="Additive",
        description="O | Item #00647 | Table 0371 - Additive",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_8",
            "preparation",
            "OM4.8",
        ),
        serialization_alias="OM4.8",
        title="Preparation",
        description="O | Item #00648",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_9",
            "special_handling_requirements",
            "OM4.9",
        ),
        serialization_alias="OM4.9",
        title="Special Handling Requirements",
        description="O | Item #00649",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_10: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_10",
            "normal_collection_volume",
            "OM4.10",
        ),
        serialization_alias="OM4.10",
        title="Normal Collection Volume",
        description="O | Item #00650",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_11: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_11",
            "minimum_collection_volume",
            "OM4.11",
        ),
        serialization_alias="OM4.11",
        title="Minimum Collection Volume",
        description="O | Item #00651",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_12",
            "specimen_requirements",
            "OM4.12",
        ),
        serialization_alias="OM4.12",
        title="Specimen Requirements",
        description="O | Item #00652",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om4_13: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_13",
            "specimen_priorities",
            "OM4.13",
        ),
        serialization_alias="OM4.13",
        title="Specimen Priorities",
        description="O | Item #00653 | Table 0027 - Priority | LEN:1",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    om4_14: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om4_14",
            "specimen_retention_time",
            "OM4.14",
        ),
        serialization_alias="OM4.14",
        title="Specimen Retention Time",
        description="O | Item #00654",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("om4_1", "om4_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
