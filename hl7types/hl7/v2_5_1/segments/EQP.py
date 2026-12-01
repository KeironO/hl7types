"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: EQP
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TS import TS


class EQP(HL7Segment):
    """Equipment/log Service (S13.4.12).

    Attributes
    ----------
    eqp_1 : CE
        EQP.1 - Event type (CE) R S13.4.12.1 | 0450 - Event type

    eqp_2 : str | None
        EQP.2 - File Name (ST) O S13.4.12.2

    eqp_3 : TS
        EQP.3 - Start Date/Time (TS) R S10.6.4.4

    eqp_4 : TS | None
        EQP.4 - End Date/Time (TS) O S13.4.12.4

    eqp_5 : str
        EQP.5 - Transaction Data (FT) R S13.4.12.5
    """

    segment_id = 'EQP'
    version = '2.5.1'

    eqp_1: CE = Field(
        validation_alias=AliasChoices(
            "eqp_1",
            "event_type",
            "EQP.1",
        ),
        serialization_alias="EQP.1",
        title="Event type",
        description="R | Item #01430 | Table 0450 - Event type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    eqp_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eqp_2",
            "file_name",
            "EQP.2",
        ),
        serialization_alias="EQP.2",
        title="File Name",
        description="O | Item #01431 | LEN:20",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eqp_3: TS = Field(
        validation_alias=AliasChoices(
            "eqp_3",
            "start_date_time",
            "EQP.3",
        ),
        serialization_alias="EQP.3",
        title="Start Date/Time",
        description="R | Item #01202",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    eqp_4: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eqp_4",
            "end_date_time",
            "EQP.4",
        ),
        serialization_alias="EQP.4",
        title="End Date/Time",
        description="O | Item #01432",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eqp_5: str = Field(
        validation_alias=AliasChoices(
            "eqp_5",
            "transaction_data",
            "EQP.5",
        ),
        serialization_alias="EQP.5",
        title="Transaction Data",
        description="R | Item #01433",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'FT', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
