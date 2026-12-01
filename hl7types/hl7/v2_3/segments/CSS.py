"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CSS
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TS import TS


class CSS(HL7Segment):
    """Clinical Study Data Schedule (S7.7.3).

    Attributes
    ----------
    css_1 : CE | None
        CSS.1 - Study Scheduled Time Point (CE) O S7.7.3

    css_2 : TS | None
        CSS.2 - Study Scheduled Patient Time Point (TS) O S7.7.3.2

    css_3 : list[CE] | None
        CSS.3 - Study Quality Control Codes (CE) O rep S7.7.3.3
    """

    segment_id = 'CSS'
    version = '2.3'

    css_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "css_1",
            "study_scheduled_time_point",
            "CSS.1",
        ),
        serialization_alias="CSS.1",
        title="Study Scheduled Time Point",
        description="O | Item #01055",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    css_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "css_2",
            "study_scheduled_patient_time_point",
            "CSS.2",
        ),
        serialization_alias="CSS.2",
        title="Study Scheduled Patient Time Point",
        description="O | Item #01056",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    css_3: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "css_3",
            "study_quality_control_codes",
            "CSS.3",
        ),
        serialization_alias="CSS.3",
        title="Study Quality Control Codes",
        description="O | Item #01057",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
