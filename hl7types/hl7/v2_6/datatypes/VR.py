"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: VR
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class VR(HL7Composite):
    """Value range (S2.A.82).

    Attributes
    ----------
    vr_1 : str | None
        VR.1 (opt) - First Data Code Value (ST)

    vr_2 : str | None
        VR.2 (opt) - Last Data Code Value (ST)
    """

    datatype_id = 'VR'
    version = '2.6'

    vr_1: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "vr_1",
            "first_data_code_value",
            "VR.1",
        ),
        serialization_alias="VR.1",
        title="First Data Code Value",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    vr_2: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "vr_2",
            "last_data_code_value",
            "VR.2",
        ),
        serialization_alias="VR.2",
        title="Last Data Code Value",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
