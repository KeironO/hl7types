"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ECR
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TS import TS


class ECR(HL7Segment):
    """Equipment Command Response (S13.4.6).

    Attributes
    ----------
    ecr_1 : CE
        ECR.1 - Command Response (CE) R S13.4.6.1 | 0387 - Command response

    ecr_2 : TS
        ECR.2 - Date/Time Completed (TS) R S13.4.6.2

    ecr_3 : list[str] | None
        ECR.3 - Command Response Parameters (ST) O rep S13.4.6.3
    """

    segment_id = 'ECR'
    version = '2.4'

    ecr_1: CE = Field(
        validation_alias=AliasChoices(
            "ecr_1",
            "command_response",
            "ECR.1",
        ),
        serialization_alias="ECR.1",
        title="Command Response",
        description="R | Item #01395 | Table 0387 - Command response",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    ecr_2: TS = Field(
        validation_alias=AliasChoices(
            "ecr_2",
            "date_time_completed",
            "ECR.2",
        ),
        serialization_alias="ECR.2",
        title="Date/Time Completed",
        description="R | Item #01396",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    ecr_3: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ecr_3",
            "command_response_parameters",
            "ECR.3",
        ),
        serialization_alias="ECR.3",
        title="Command Response Parameters",
        description="O | Item #01397 | LEN:65536",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
