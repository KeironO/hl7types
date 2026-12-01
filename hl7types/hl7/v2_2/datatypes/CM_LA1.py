"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_LA1
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .AD import AD


class CM_LA1(HL7Composite):
    """Location with address information.

    Attributes
    ----------
    cm_la1_1 : str | None
        CM_LA1.1 (opt) - Dispense / Deliver to Location (CM)

    cm_la1_2 : AD | None
        CM_LA1.2 (opt) - location (AD)
    """

    datatype_id = 'CM_LA1'
    version = '2.2'

    cm_la1_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_1",
            "dispense_deliver_to_location",
            "CM_LA1.1",
        ),
        serialization_alias="CM_LA1.1",
        title="Dispense / Deliver to Location",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_2: Optional[AD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_2",
            "location",
            "CM_LA1.2",
        ),
        serialization_alias="CM_LA1.2",
        title="location",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'AD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
