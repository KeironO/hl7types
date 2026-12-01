"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_PLN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_PLN(HL7Composite):
    """Practitioner id numbers.

    Attributes
    ----------
    cm_pln_1 : str | None
        CM_PLN.1 (opt) - ID number (ST)

    cm_pln_2 : str | None
        CM_PLN.2 (opt) - type of ID number (ID) (ID)

    cm_pln_3 : str | None
        CM_PLN.3 (opt) - state/other qualifiying info (ST)
    """

    datatype_id = 'CM_PLN'
    version = '2.2'

    cm_pln_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pln_1",
            "id_number",
            "CM_PLN.1",
        ),
        serialization_alias="CM_PLN.1",
        title="ID number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pln_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pln_2",
            "type_of_id_number_id",
            "CM_PLN.2",
        ),
        serialization_alias="CM_PLN.2",
        title="type of ID number (ID)",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pln_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pln_3",
            "state_other_qualifiying_info",
            "CM_PLN.3",
        ),
        serialization_alias="CM_PLN.3",
        title="state/other qualifiying info",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
