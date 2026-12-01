"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: MSG
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class MSG(HL7Composite):
    """Message type (S2.24.1.9).

    Attributes
    ----------
    msg_1 : str | None
        MSG.1 (opt) - message type (ID)

    msg_2 : str | None
        MSG.2 (opt) - trigger event (ID)

    msg_3 : str | None
        MSG.3 (opt) - message structure (ID)
    """

    datatype_id = 'MSG'
    version = '2.3.1'

    msg_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msg_1",
            "message_type",
            "MSG.1",
        ),
        serialization_alias="MSG.1",
        title="message type",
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
        title="trigger event",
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
        title="message structure",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
