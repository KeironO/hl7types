"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: EIP
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .EI import EI


class EIP(HL7Composite):
    """Entity identifier pair (S2.A.1.26).

    Attributes
    ----------
    eip_1 : EI | None
        EIP.1 (opt) - Placer Assigned Identifier (EI)

    eip_2 : EI | None
        EIP.2 (opt) - Filler Assigned Identifier (EI)
    """

    datatype_id = 'EIP'
    version = '2.5.1'

    eip_1: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eip_1",
            "placer_assigned_identifier",
            "EIP.1",
        ),
        serialization_alias="EIP.1",
        title="Placer Assigned Identifier",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eip_2: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eip_2",
            "filler_assigned_identifier",
            "EIP.2",
        ),
        serialization_alias="EIP.2",
        title="Filler Assigned Identifier",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
