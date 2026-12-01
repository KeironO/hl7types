"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_PI
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_PI(HL7Composite):
    """Person identifier (S11).

    Attributes
    ----------
    cm_pi_1 : str | None
        CM_PI.1 (opt) - ID number (ST) (ST)

    cm_pi_2 : str | None
        CM_PI.2 (opt) - type of ID number (IS) (IS)

    cm_pi_3 : str | None
        CM_PI.3 (opt) - other qualifying info (ST)
    """

    datatype_id = 'CM_PI'
    version = '2.3'

    cm_pi_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pi_1",
            "id_number_st",
            "CM_PI.1",
        ),
        serialization_alias="CM_PI.1",
        title="ID number (ST)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pi_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pi_2",
            "type_of_id_number_is",
            "CM_PI.2",
        ),
        serialization_alias="CM_PI.2",
        title="type of ID number (IS)",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pi_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pi_3",
            "other_qualifying_info",
            "CM_PI.3",
        ),
        serialization_alias="CM_PI.3",
        title="other qualifying info",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
