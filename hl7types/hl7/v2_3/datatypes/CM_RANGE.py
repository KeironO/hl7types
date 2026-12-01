"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_RANGE
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE


class CM_RANGE(HL7Composite):
    """Wertebereich.

    Attributes
    ----------
    cm_range_1 : CE | None
        CM_RANGE.1 (opt) - Low Value (CE)

    cm_range_2 : CE | None
        CM_RANGE.2 (opt) - High Value (CE)
    """

    datatype_id = 'CM_RANGE'
    version = '2.3'

    cm_range_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_range_1",
            "low_value",
            "CM_RANGE.1",
        ),
        serialization_alias="CM_RANGE.1",
        title="Low Value",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_range_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_range_2",
            "high_value",
            "CM_RANGE.2",
        ),
        serialization_alias="CM_RANGE.2",
        title="High Value",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
