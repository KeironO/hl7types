"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RMC
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CWE import CWE
from .MOP import MOP


class RMC(HL7Composite):
    """Room coverage (S2.A.64).

    Attributes
    ----------
    rmc_1 : CWE
        RMC.1 (req) - Room Type (CWE)

    rmc_2 : CWE | None
        RMC.2 (opt) - Amount Type (CWE)

    rmc_4 : MOP
        RMC.4 (req) - Money or Percentage (MOP)
    """

    datatype_id = 'RMC'
    version = '2.8.1'

    rmc_1: CWE = Field(
        validation_alias=AliasChoices(
            "rmc_1",
            "room_type",
            "RMC.1",
        ),
        serialization_alias="RMC.1",
        title="Room Type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rmc_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rmc_2",
            "amount_type",
            "RMC.2",
        ),
        serialization_alias="RMC.2",
        title="Amount Type",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rmc_4: MOP = Field(
        validation_alias=AliasChoices(
            "rmc_4",
            "money_or_percentage",
            "RMC.4",
        ),
        serialization_alias="RMC.4",
        title="Money or Percentage",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'MOP', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
