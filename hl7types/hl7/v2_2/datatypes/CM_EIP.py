"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_EIP
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_EIP(HL7Composite):
    """Parent order.

    Attributes
    ----------
    cm_eip_1 : str | None
        CM_EIP.1 (opt) - parent´s placer order number (ST)

    cm_eip_2 : str | None
        CM_EIP.2 (opt) - parent´s filler order number (ST)
    """

    datatype_id = 'CM_EIP'
    version = '2.2'

    cm_eip_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_eip_1",
            "parent_s_placer_order_number",
            "CM_EIP.1",
        ),
        serialization_alias="CM_EIP.1",
        title="parent´s placer order number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_eip_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_eip_2",
            "parent_s_filler_order_number",
            "CM_EIP.2",
        ),
        serialization_alias="CM_EIP.2",
        title="parent´s filler order number",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
