"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: FN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class FN(HL7Composite):
    """Familiy name (S2.9.19).

    Attributes
    ----------
    fn_1 : str | None
        FN.1 (opt) - surname (ST)

    fn_2 : str | None
        FN.2 (opt) - own surname prefix (ST)

    fn_3 : str | None
        FN.3 (opt) - own surname (ST)

    fn_4 : str | None
        FN.4 (opt) - surname prefix from partner/spouse (ST)

    fn_5 : str | None
        FN.5 (opt) - surname from partner/spouse (ST)
    """

    datatype_id = 'FN'
    version = '2.4'

    fn_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fn_1",
            "surname",
            "FN.1",
        ),
        serialization_alias="FN.1",
        title="surname",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fn_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fn_2",
            "own_surname_prefix",
            "FN.2",
        ),
        serialization_alias="FN.2",
        title="own surname prefix",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fn_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fn_3",
            "own_surname",
            "FN.3",
        ),
        serialization_alias="FN.3",
        title="own surname",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fn_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fn_4",
            "surname_prefix_from_partner_spouse",
            "FN.4",
        ),
        serialization_alias="FN.4",
        title="surname prefix from partner/spouse",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fn_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fn_5",
            "surname_from_partner_spouse",
            "FN.5",
        ),
        serialization_alias="FN.5",
        title="surname from partner/spouse",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
