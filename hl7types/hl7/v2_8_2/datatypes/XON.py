"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: XON
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CWE import CWE
from .HD import HD


class XON(HL7Composite):
    """Extended composite name and identification number for organizations (S2.A.89).

    Attributes
    ----------
    xon_1 : str | None
        XON.1 (opt) - Organization Name (ST)

    xon_2 : CWE | None
        XON.2 (opt) - Organization Name Type Code (CWE)

    xon_6 : HD | None
        XON.6 (opt) - Assigning Authority (HD)

    xon_7 : str | None
        XON.7 (opt) - Identifier Type Code (ID)

    xon_8 : HD | None
        XON.8 (opt) - Assigning Facility (HD)

    xon_9 : str | None
        XON.9 (opt) - Name Representation Code (ID)

    xon_10 : str | None
        XON.10 (opt) - Organization Identifier (ST)
    """

    datatype_id = 'XON'
    version = '2.8.2'

    xon_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_1",
            "organization_name",
            "XON.1",
        ),
        serialization_alias="XON.1",
        title="Organization Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_2",
            "organization_name_type_code",
            "XON.2",
        ),
        serialization_alias="XON.2",
        title="Organization Name Type Code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_6: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_6",
            "assigning_authority",
            "XON.6",
        ),
        serialization_alias="XON.6",
        title="Assigning Authority",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_7: Optional[str] = Field(
        default=None,
        max_length=5,
        validation_alias=AliasChoices(
            "xon_7",
            "identifier_type_code",
            "XON.7",
        ),
        serialization_alias="XON.7",
        title="Identifier Type Code",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_8: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_8",
            "assigning_facility",
            "XON.8",
        ),
        serialization_alias="XON.8",
        title="Assigning Facility",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_9: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "xon_9",
            "name_representation_code",
            "XON.9",
        ),
        serialization_alias="XON.9",
        title="Name Representation Code",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_10",
            "organization_identifier",
            "XON.10",
        ),
        serialization_alias="XON.10",
        title="Organization Identifier",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
