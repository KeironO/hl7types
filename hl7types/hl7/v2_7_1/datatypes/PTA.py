"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: PTA
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CWE import CWE
from .MOP import MOP


class PTA(HL7Composite):
    """Policy type and amount (S2.A.58).

    Attributes
    ----------
    pta_1 : CWE
        PTA.1 (req) - Policy Type (CWE)

    pta_2 : CWE | None
        PTA.2 (opt) - Amount Class (CWE)

    pta_4 : MOP
        PTA.4 (req) - Money or Percentage (MOP)
    """

    datatype_id = 'PTA'
    version = '2.7.1'

    pta_1: CWE = Field(
        validation_alias=AliasChoices(
            "pta_1",
            "policy_type",
            "PTA.1",
        ),
        serialization_alias="PTA.1",
        title="Policy Type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pta_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pta_2",
            "amount_class",
            "PTA.2",
        ),
        serialization_alias="PTA.2",
        title="Amount Class",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pta_4: MOP = Field(
        validation_alias=AliasChoices(
            "pta_4",
            "money_or_percentage",
            "PTA.4",
        ),
        serialization_alias="PTA.4",
        title="Money or Percentage",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'MOP', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
