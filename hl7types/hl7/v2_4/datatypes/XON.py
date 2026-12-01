"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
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
    """Extended composite name and identification number for organizations (S2.9.53).

    Attributes
    ----------
    xon_1 : str | None
        XON.1 (opt) - organization name (ST)

    xon_2 : str | None
        XON.2 (opt) - organization name type code (IS)

    xon_3 : str | None
        XON.3 (opt) - ID number (NM) (NM)

    xon_4 : str | None
        XON.4 (opt) - check digit (NM) (NM)

    xon_5 : str | None
        XON.5 (opt) - code identifying the check digit scheme employed (ID)

    xon_6 : HD | None
        XON.6 (opt) - assigning authority (HD)

    xon_7 : str | None
        XON.7 (opt) - identifier type code (IS) (IS)

    xon_8 : HD | None
        XON.8 (opt) - assigning facility ID (HD)

    xon_9 : str | None
        XON.9 (opt) - Name Representation code (ID)
    """

    datatype_id = 'XON'
    version = '2.4'

    xon_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_1",
            "organization_name",
            "XON.1",
        ),
        serialization_alias="XON.1",
        title="organization name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_2",
            "organization_name_type_code",
            "XON.2",
        ),
        serialization_alias="XON.2",
        title="organization name type code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_3",
            "id_number_nm",
            "XON.3",
        ),
        serialization_alias="XON.3",
        title="ID number (NM)",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_4",
            "check_digit_nm",
            "XON.4",
        ),
        serialization_alias="XON.4",
        title="check digit (NM)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_5",
            "code_identifying_the_check_digit_scheme_employed",
            "XON.5",
        ),
        serialization_alias="XON.5",
        title="code identifying the check digit scheme employed",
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
        title="assigning authority",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_7",
            "identifier_type_code_is",
            "XON.7",
        ),
        serialization_alias="XON.7",
        title="identifier type code (IS)",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_8: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_8",
            "assigning_facility_id",
            "XON.8",
        ),
        serialization_alias="XON.8",
        title="assigning facility ID",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xon_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xon_9",
            "name_representation_code",
            "XON.9",
        ),
        serialization_alias="XON.9",
        title="Name Representation code",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("xon_3", "xon_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
