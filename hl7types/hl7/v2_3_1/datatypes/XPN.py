"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: XPN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .FN import FN


class XPN(HL7Composite):
    """Extended person name (S2.8.51).

    Attributes
    ----------
    xpn_1 : FN | None
        XPN.1 (opt) - family+last name (FN)

    xpn_2 : str | None
        XPN.2 (opt) - given name (ST)

    xpn_3 : str | None
        XPN.3 (opt) - middle initial or name (ST)

    xpn_4 : str | None
        XPN.4 (opt) - suffix (e.g., JR or III) (ST)

    xpn_5 : str | None
        XPN.5 (opt) - prefix (e.g., DR) (ST)

    xpn_6 : str | None
        XPN.6 (opt) - degree (e.g., MD) (IS)

    xpn_7 : str | None
        XPN.7 (opt) - name type code (ID)

    xpn_8 : str | None
        XPN.8 (opt) - Name Representation code (ID)
    """

    datatype_id = 'XPN'
    version = '2.3.1'

    xpn_1: Optional[FN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_1",
            "family_last_name",
            "XPN.1",
        ),
        serialization_alias="XPN.1",
        title="family+last name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'FN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_2",
            "given_name",
            "XPN.2",
        ),
        serialization_alias="XPN.2",
        title="given name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_3",
            "middle_initial_or_name",
            "XPN.3",
        ),
        serialization_alias="XPN.3",
        title="middle initial or name",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_4",
            "suffix_e_g_jr_or_iii",
            "XPN.4",
        ),
        serialization_alias="XPN.4",
        title="suffix (e.g., JR or III)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_5",
            "prefix_e_g_dr",
            "XPN.5",
        ),
        serialization_alias="XPN.5",
        title="prefix (e.g., DR)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_6",
            "degree_e_g_md",
            "XPN.6",
        ),
        serialization_alias="XPN.6",
        title="degree (e.g., MD)",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_7",
            "name_type_code",
            "XPN.7",
        ),
        serialization_alias="XPN.7",
        title="name type code",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_8",
            "name_representation_code",
            "XPN.8",
        ),
        serialization_alias="XPN.8",
        title="Name Representation code",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
