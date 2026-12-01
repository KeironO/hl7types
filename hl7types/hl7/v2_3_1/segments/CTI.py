"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: CTI
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.EI import EI


class CTI(HL7Segment):
    """CTI - clinical trial identification segment (S7.7.4).

    Attributes
    ----------
    cti_1 : EI
        CTI.1 - Sponsor Study ID (EI) R S8.10.2.2

    cti_2 : CE | None
        CTI.2 - Study Phase Identifier (CE) C S8.10.3.2

    cti_3 : CE | None
        CTI.3 - Study Scheduled Time Point (CE) O S7.7.4.3
    """

    segment_id = 'CTI'
    version = '2.3.1'

    cti_1: EI = Field(
        validation_alias=AliasChoices(
            "cti_1",
            "sponsor_study_id",
            "CTI.1",
        ),
        serialization_alias="CTI.1",
        title="Sponsor Study ID",
        description="R | Item #01011",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    cti_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cti_2",
            "study_phase_identifier",
            "CTI.2",
        ),
        serialization_alias="CTI.2",
        title="Study Phase Identifier",
        description="C | Item #01022",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cti_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cti_3",
            "study_scheduled_time_point",
            "CTI.3",
        ),
        serialization_alias="CTI.3",
        title="Study Scheduled Time Point",
        description="O | Item #01055",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
