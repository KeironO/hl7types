"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: XON
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .HD import HD

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class XON(HL7Composite):
    """Extended composite name and identification number for organizations (S2.A.87).

    Attributes
    ----------
    xon_1 : str | None
        XON.1 (opt) - Organization Name (ST)

    xon_2 : str | None
        XON.2 (opt) - Organization Name Type Code (IS)

    xon_3 : str | None
        XON.3 (opt) - ID Number (NM)

    xon_4 : str | None
        XON.4 (opt) - Identifier Check Digit (NM)

    xon_5 : str | None
        XON.5 (opt) - Check Digit Scheme (ID)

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
    version = '2.6'

    xon_1: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "xon_1",
            "organization_name",
            "XON.1",
        ),
        serialization_alias="XON.1",
        title="Organization Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_2: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "xon_2",
            "organization_name_type_code",
            "XON.2",
        ),
        serialization_alias="XON.2",
        title="Organization Name Type Code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_3: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "xon_3",
            "id_number",
            "XON.3",
        ),
        serialization_alias="XON.3",
        title="ID Number",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_4: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "xon_4",
            "identifier_check_digit",
            "XON.4",
        ),
        serialization_alias="XON.4",
        title="Identifier Check Digit",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_5: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "xon_5",
            "check_digit_scheme",
            "XON.5",
        ),
        serialization_alias="XON.5",
        title="Check Digit Scheme",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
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
        max_length=20,
        validation_alias=AliasChoices(
            "xon_10",
            "organization_identifier",
            "XON.10",
        ),
        serialization_alias="XON.10",
        title="Organization Identifier",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("xon_3", "xon_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
