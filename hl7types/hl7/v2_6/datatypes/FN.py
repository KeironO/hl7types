"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: FN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class FN(HL7Composite):
    """Family name (S2.A.30).

    Attributes
    ----------
    fn_1 : str
        FN.1 (req) - Surname (ST)

    fn_2 : str | None
        FN.2 (opt) - Own Surname Prefix (ST)

    fn_3 : str | None
        FN.3 (opt) - Own Surname (ST)

    fn_4 : str | None
        FN.4 (opt) - Surname Prefix from Partner/Spouse (ST)

    fn_5 : str | None
        FN.5 (opt) - Surname from Partner/Spouse (ST)
    """

    datatype_id = 'FN'
    version = '2.6'

    fn_1: str = Field(
        max_length=50,
        validation_alias=AliasChoices(
            "fn_1",
            "surname",
            "FN.1",
        ),
        serialization_alias="FN.1",
        title="Surname",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    fn_2: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "fn_2",
            "own_surname_prefix",
            "FN.2",
        ),
        serialization_alias="FN.2",
        title="Own Surname Prefix",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fn_3: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "fn_3",
            "own_surname",
            "FN.3",
        ),
        serialization_alias="FN.3",
        title="Own Surname",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fn_4: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "fn_4",
            "surname_prefix_from_partner_spouse",
            "FN.4",
        ),
        serialization_alias="FN.4",
        title="Surname Prefix from Partner/Spouse",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fn_5: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "fn_5",
            "surname_from_partner_spouse",
            "FN.5",
        ),
        serialization_alias="FN.5",
        title="Surname from Partner/Spouse",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
