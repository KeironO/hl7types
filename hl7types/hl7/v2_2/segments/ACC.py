"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: ACC
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.TS import TS


class ACC(HL7Segment):
    """ACCIDENT (S6.4.8).

    Attributes
    ----------
    acc_1 : TS | None
        ACC.1 - Accident date / time (TS) NA S6.4.8.1

    acc_2 : str | None
        ACC.2 - Accident code (ID) NA S6.4.8.2 | 0050 - ACCIDENT CODE

    acc_3 : str | None
        ACC.3 - Accident location (ST) NA S6.4.8.3
    """

    segment_id = 'ACC'
    version = '2.2'

    acc_1: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_1",
            "accident_date_time",
            "ACC.1",
        ),
        serialization_alias="ACC.1",
        title="Accident date / time",
        description="NA | Item #00527",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_2",
            "accident_code",
            "ACC.2",
        ),
        serialization_alias="ACC.2",
        title="Accident code",
        description="NA | Item #00528 | Table 0050 - ACCIDENT CODE | LEN:2",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_3",
            "accident_location",
            "ACC.3",
        ),
        serialization_alias="ACC.3",
        title="Accident location",
        description="NA | Item #00529 | LEN:25",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
