"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: PN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .FN import FN


class PN(HL7Composite):
    """Person name (S2.9.30).

    Attributes
    ----------
    pn_1 : FN | None
        PN.1 (opt) - family name (FN)

    pn_2 : str | None
        PN.2 (opt) - given name (ST)

    pn_3 : str | None
        PN.3 (opt) - second and further given names or initials thereof (ST)

    pn_4 : str | None
        PN.4 (opt) - suffix (e.g., JR or III) (ST)

    pn_5 : str | None
        PN.5 (opt) - prefix (e.g., DR) (ST)

    pn_6 : str | None
        PN.6 (opt) - degree (e.g., MD) (IS)
    """

    datatype_id = 'PN'
    version = '2.4'

    pn_1: Optional[FN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pn_1",
            "family_name",
            "PN.1",
        ),
        serialization_alias="PN.1",
        title="family name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'FN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pn_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pn_2",
            "given_name",
            "PN.2",
        ),
        serialization_alias="PN.2",
        title="given name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pn_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pn_3",
            "second_and_further_given_names_or_initials_thereof",
            "PN.3",
        ),
        serialization_alias="PN.3",
        title="second and further given names or initials thereof",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pn_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pn_4",
            "suffix_e_g_jr_or_iii",
            "PN.4",
        ),
        serialization_alias="PN.4",
        title="suffix (e.g., JR or III)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pn_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pn_5",
            "prefix_e_g_dr",
            "PN.5",
        ),
        serialization_alias="PN.5",
        title="prefix (e.g., DR)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pn_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pn_6",
            "degree_e_g_md",
            "PN.6",
        ),
        serialization_alias="PN.6",
        title="degree (e.g., MD)",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
