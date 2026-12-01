"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CX
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CWE import CWE
from .HD import HD

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class CX(HL7Composite):
    """Extended composite id with check digit (S2.A.14).

    Attributes
    ----------
    cx_1 : str
        CX.1 (req) - ID Number (ST)

    cx_2 : str | None
        CX.2 (opt) - Identifier Check Digit (ST)

    cx_3 : str | None
        CX.3 (opt) - Check Digit Scheme (ID)

    cx_4 : HD | None
        CX.4 (opt) - Assigning Authority (HD)

    cx_5 : str
        CX.5 (req) - Identifier Type Code (ID)

    cx_6 : HD | None
        CX.6 (opt) - Assigning Facility (HD)

    cx_7 : str | None
        CX.7 (opt) - Effective Date (DT)

    cx_8 : str | None
        CX.8 (opt) - Expiration Date (DT)

    cx_9 : CWE | None
        CX.9 (opt) - Assigning Jurisdiction (CWE)

    cx_10 : CWE | None
        CX.10 (opt) - Assigning Agency or Department (CWE)

    cx_11 : str | None
        CX.11 (opt) - Security Check (ST)

    cx_12 : str | None
        CX.12 (opt) - Security Check Scheme (ID)
    """

    datatype_id = 'CX'
    version = '2.8.2'

    cx_1: str = Field(
        validation_alias=AliasChoices(
            "cx_1",
            "id_number",
            "CX.1",
        ),
        serialization_alias="CX.1",
        title="ID Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    cx_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_2",
            "identifier_check_digit",
            "CX.2",
        ),
        serialization_alias="CX.2",
        title="Identifier Check Digit",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_3: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "cx_3",
            "check_digit_scheme",
            "CX.3",
        ),
        serialization_alias="CX.3",
        title="Check Digit Scheme",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_4: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_4",
            "assigning_authority",
            "CX.4",
        ),
        serialization_alias="CX.4",
        title="Assigning Authority",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_5: str = Field(
        max_length=5,
        validation_alias=AliasChoices(
            "cx_5",
            "identifier_type_code",
            "CX.5",
        ),
        serialization_alias="CX.5",
        title="Identifier Type Code",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    cx_6: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_6",
            "assigning_facility",
            "CX.6",
        ),
        serialization_alias="CX.6",
        title="Assigning Facility",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_7",
            "effective_date",
            "CX.7",
        ),
        serialization_alias="CX.7",
        title="Effective Date",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_8",
            "expiration_date",
            "CX.8",
        ),
        serialization_alias="CX.8",
        title="Expiration Date",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_9: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_9",
            "assigning_jurisdiction",
            "CX.9",
        ),
        serialization_alias="CX.9",
        title="Assigning Jurisdiction",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_10: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_10",
            "assigning_agency_or_department",
            "CX.10",
        ),
        serialization_alias="CX.10",
        title="Assigning Agency or Department",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_11",
            "security_check",
            "CX.11",
        ),
        serialization_alias="CX.11",
        title="Security Check",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_12: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "cx_12",
            "security_check_scheme",
            "CX.12",
        ),
        serialization_alias="CX.12",
        title="Security Check Scheme",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cx_7", "cx_8", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
