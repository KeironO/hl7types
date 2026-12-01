"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: MOC
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE
from .MO import MO


class MOC(HL7Composite):
    """Charge to practise.

    Attributes
    ----------
    moc_1 : MO | None
        MOC.1 (opt) - dollar amount (MO)

    moc_2 : CE | None
        MOC.2 (opt) - charge code (CE)
    """

    datatype_id = 'MOC'
    version = '2.3.1'

    moc_1: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "moc_1",
            "dollar_amount",
            "MOC.1",
        ),
        serialization_alias="MOC.1",
        title="dollar amount",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    moc_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "moc_2",
            "charge_code",
            "MOC.2",
        ),
        serialization_alias="MOC.2",
        title="charge code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
