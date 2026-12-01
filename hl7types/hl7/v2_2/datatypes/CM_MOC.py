"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_MOC
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_MOC(HL7Composite):
    """Charge to practise.

    Attributes
    ----------
    cm_moc_1 : str | None
        CM_MOC.1 (opt) - dollar amount (ST)

    cm_moc_2 : str | None
        CM_MOC.2 (opt) - charge code (ST)
    """

    datatype_id = 'CM_MOC'
    version = '2.2'

    cm_moc_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_moc_1",
            "dollar_amount",
            "CM_MOC.1",
        ),
        serialization_alias="CM_MOC.1",
        title="dollar amount",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_moc_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_moc_2",
            "charge_code",
            "CM_MOC.2",
        ),
        serialization_alias="CM_MOC.2",
        title="charge code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
