"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_MSG
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_MSG(HL7Composite):
    """Message type.

    Attributes
    ----------
    cm_msg_1 : str | None
        CM_MSG.1 (opt) - message type (ID)

    cm_msg_2 : str | None
        CM_MSG.2 (opt) - Trigger Event (ID)
    """

    datatype_id = 'CM_MSG'
    version = '2.2'

    cm_msg_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_msg_1",
            "message_type",
            "CM_MSG.1",
        ),
        serialization_alias="CM_MSG.1",
        title="message type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_msg_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_msg_2",
            "trigger_event",
            "CM_MSG.2",
        ),
        serialization_alias="CM_MSG.2",
        title="Trigger Event",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
