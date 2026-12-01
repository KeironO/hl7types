"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ACC
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TS import TS
from ..datatypes.XAD import XAD
from ..datatypes.XCN import XCN


class ACC(HL7Segment):
    """Accident (S6.5.9).

    Attributes
    ----------
    acc_1 : TS | None
        ACC.1 - Accident Date/Time (TS) O S6.5.9.1

    acc_2 : CE | None
        ACC.2 - Accident Code (CE) O S6.5.9.2 | 0050 - Accident Code

    acc_3 : str | None
        ACC.3 - Accident Location (ST) O S6.5.9.3

    acc_4 : CE | None
        ACC.4 - Auto Accident State (CE) O S6.5.9.4 | 0347 - State/province

    acc_5 : str | None
        ACC.5 - Accident Job Related Indicator (ID) O S6.5.9.5 | 0136 - Yes/no indicator

    acc_6 : str | None
        ACC.6 - Accident Death Indicator (ID) O S6.5.9.6 | 0136 - Yes/no indicator

    acc_7 : XCN | None
        ACC.7 - Entered By (XCN) O S4.5.1.10

    acc_8 : str | None
        ACC.8 - Accident Description (ST) O S6.5.9.8

    acc_9 : str | None
        ACC.9 - Brought In By (ST) O S6.5.9.9

    acc_10 : str | None
        ACC.10 - Police Notified Indicator (ID) O S6.5.9.10 | 0136 - Yes/no indicator

    acc_11 : XAD | None
        ACC.11 - Accident Address (XAD) O S6.5.9.11
    """

    segment_id = 'ACC'
    version = '2.5.1'

    acc_1: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_1",
            "accident_date_time",
            "ACC.1",
        ),
        serialization_alias="ACC.1",
        title="Accident Date/Time",
        description="O | Item #00527",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_2",
            "accident_code",
            "ACC.2",
        ),
        serialization_alias="ACC.2",
        title="Accident Code",
        description="O | Item #00528 | Table 0050 - Accident Code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_3",
            "accident_location",
            "ACC.3",
        ),
        serialization_alias="ACC.3",
        title="Accident Location",
        description="O | Item #00529 | LEN:25",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_4",
            "auto_accident_state",
            "ACC.4",
        ),
        serialization_alias="ACC.4",
        title="Auto Accident State",
        description="O | Item #00812 | Table 0347 - State/province",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_5",
            "accident_job_related_indicator",
            "ACC.5",
        ),
        serialization_alias="ACC.5",
        title="Accident Job Related Indicator",
        description="O | Item #00813 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_6",
            "accident_death_indicator",
            "ACC.6",
        ),
        serialization_alias="ACC.6",
        title="Accident Death Indicator",
        description="O | Item #00814 | Table 0136 - Yes/no indicator | LEN:12",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_7: Optional[XCN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_7",
            "entered_by",
            "ACC.7",
        ),
        serialization_alias="ACC.7",
        title="Entered By",
        description="O | Item #00224",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_8",
            "accident_description",
            "ACC.8",
        ),
        serialization_alias="ACC.8",
        title="Accident Description",
        description="O | Item #01503 | LEN:25",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_9",
            "brought_in_by",
            "ACC.9",
        ),
        serialization_alias="ACC.9",
        title="Brought In By",
        description="O | Item #01504 | LEN:80",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_10",
            "police_notified_indicator",
            "ACC.10",
        ),
        serialization_alias="ACC.10",
        title="Police Notified Indicator",
        description="O | Item #01505 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    acc_11: Optional[XAD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "acc_11",
            "accident_address",
            "ACC.11",
        ),
        serialization_alias="ACC.11",
        title="Accident Address",
        description="O | Item #01853",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
