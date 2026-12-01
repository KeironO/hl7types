"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PI
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class PI(HL7Composite):
    """Person identifier (S11).

    Attributes
    ----------
    pi_1 : str | None
        PI.1 (opt) - ID number (ST) (ST)

    pi_2 : str | None
        PI.2 (opt) - type of ID number (IS) (IS)

    pi_3 : str | None
        PI.3 (opt) - other qualifying info (ST)
    """

    datatype_id = 'PI'
    version = '2.3.1'

    pi_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pi_1",
            "id_number_st",
            "PI.1",
        ),
        serialization_alias="PI.1",
        title="ID number (ST)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pi_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pi_2",
            "type_of_id_number_is",
            "PI.2",
        ),
        serialization_alias="PI.2",
        title="type of ID number (IS)",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pi_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pi_3",
            "other_qualifying_info",
            "PI.3",
        ),
        serialization_alias="PI.3",
        title="other qualifying info",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
