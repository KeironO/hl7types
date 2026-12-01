"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: VR
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class VR(HL7Composite):
    """Value qualifier.

    Attributes
    ----------
    vr_1 : str | None
        VR.1 (opt) - first data code value (ST)

    vr_2 : str | None
        VR.2 (opt) - Last data code calue (ST)
    """

    datatype_id = 'VR'
    version = '2.3.1'

    vr_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "vr_1",
            "first_data_code_value",
            "VR.1",
        ),
        serialization_alias="VR.1",
        title="first data code value",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    vr_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "vr_2",
            "last_data_code_calue",
            "VR.2",
        ),
        serialization_alias="VR.2",
        title="Last data code calue",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
