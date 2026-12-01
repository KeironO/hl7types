"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: EQU
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.EI import EI
from ..datatypes.TS import TS


class EQU(HL7Segment):
    """Equipment Detail (S13.4.1).

    Attributes
    ----------
    equ_1 : EI
        EQU.1 - Equipment Instance Identifier (EI) R S7.4.2.18

    equ_2 : TS
        EQU.2 - Event Date/Time (TS) R S13.4.1.2

    equ_3 : CE | None
        EQU.3 - Equipment State (CE) C S13.4.1.3 | 0365 - Equipment state

    equ_4 : CE | None
        EQU.4 - Local/Remote Control State (CE) O S13.4.1.4 | 0366 - Local/remote control state

    equ_5 : CE | None
        EQU.5 - Alert Level (CE) O S13.4.1.5 | 0367 - Alert level
    """

    segment_id = 'EQU'
    version = '2.5.1'

    equ_1: EI = Field(
        validation_alias=AliasChoices(
            "equ_1",
            "equipment_instance_identifier",
            "EQU.1",
        ),
        serialization_alias="EQU.1",
        title="Equipment Instance Identifier",
        description="R | Item #01479",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    equ_2: TS = Field(
        validation_alias=AliasChoices(
            "equ_2",
            "event_date_time",
            "EQU.2",
        ),
        serialization_alias="EQU.2",
        title="Event Date/Time",
        description="R | Item #01322",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    equ_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "equ_3",
            "equipment_state",
            "EQU.3",
        ),
        serialization_alias="EQU.3",
        title="Equipment State",
        description="C | Item #01323 | Table 0365 - Equipment state",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    equ_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "equ_4",
            "local_remote_control_state",
            "EQU.4",
        ),
        serialization_alias="EQU.4",
        title="Local/Remote Control State",
        description="O | Item #01324 | Table 0366 - Local/remote control state",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    equ_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "equ_5",
            "alert_level",
            "EQU.5",
        ),
        serialization_alias="EQU.5",
        title="Alert Level",
        description="O | Item #01325 | Table 0367 - Alert level",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
