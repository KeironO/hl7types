"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: CK
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .HD import HD

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CK(HL7Composite):
    """Composite id with check digit (S2.9.5).

    Attributes
    ----------
    ck_1 : str | None
        CK.1 (opt) - ID number (NM) (NM)

    ck_2 : str | None
        CK.2 (opt) - check digit (NM) (NM)

    ck_3 : str | None
        CK.3 (opt) - code identifying the check digit scheme employed (ID)

    ck_4 : HD | None
        CK.4 (opt) - assigning authority (HD)
    """

    datatype_id = 'CK'
    version = '2.4'

    ck_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ck_1",
            "id_number_nm",
            "CK.1",
        ),
        serialization_alias="CK.1",
        title="ID number (NM)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ck_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ck_2",
            "check_digit_nm",
            "CK.2",
        ),
        serialization_alias="CK.2",
        title="check digit (NM)",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ck_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ck_3",
            "code_identifying_the_check_digit_scheme_employed",
            "CK.3",
        ),
        serialization_alias="CK.3",
        title="code identifying the check digit scheme employed",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ck_4: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ck_4",
            "assigning_authority",
            "CK.4",
        ),
        serialization_alias="CK.4",
        title="assigning authority",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("ck_1", "ck_2", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
