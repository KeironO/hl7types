"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MSG
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class MSG(HL7Composite):
    """Message type (S2.A.1.44).

    Attributes
    ----------
    msg_1 : str | None
        MSG.1 (opt) - Message Code (ID)

    msg_2 : str | None
        MSG.2 (opt) - Trigger Event (ID)

    msg_3 : str | None
        MSG.3 (opt) - Message Structure (ID)
    """

    datatype_id = 'MSG'
    version = '2.5.1'

    msg_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msg_1",
            "message_code",
            "MSG.1",
        ),
        serialization_alias="MSG.1",
        title="Message Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msg_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msg_2",
            "trigger_event",
            "MSG.2",
        ),
        serialization_alias="MSG.2",
        title="Trigger Event",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msg_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msg_3",
            "message_structure",
            "MSG.3",
        ),
        serialization_alias="MSG.3",
        title="Message Structure",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
