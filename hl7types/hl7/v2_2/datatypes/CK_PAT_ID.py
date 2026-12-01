"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CK_PAT_ID
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CK_PAT_ID(HL7Composite):
    """Ck für patienten-ids.

    Attributes
    ----------
    ck_pat_id_1 : str | None
        CK_PAT_ID.1 (opt) - Patient ID (ST)

    ck_pat_id_2 : str | None
        CK_PAT_ID.2 (opt) - Check digit (NM)

    ck_pat_id_3 : str | None
        CK_PAT_ID.3 (opt) - Check digit scheme (ID)

    ck_pat_id_4 : str | None
        CK_PAT_ID.4 (opt) - Facility ID (ID)
    """

    datatype_id = 'CK_PAT_ID'
    version = '2.2'

    ck_pat_id_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ck_pat_id_1",
            "patient_id",
            "CK_PAT_ID.1",
        ),
        serialization_alias="CK_PAT_ID.1",
        title="Patient ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ck_pat_id_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ck_pat_id_2",
            "check_digit",
            "CK_PAT_ID.2",
        ),
        serialization_alias="CK_PAT_ID.2",
        title="Check digit",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ck_pat_id_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ck_pat_id_3",
            "check_digit_scheme",
            "CK_PAT_ID.3",
        ),
        serialization_alias="CK_PAT_ID.3",
        title="Check digit scheme",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ck_pat_id_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ck_pat_id_4",
            "facility_id",
            "CK_PAT_ID.4",
        ),
        serialization_alias="CK_PAT_ID.4",
        title="Facility ID",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("ck_pat_id_2", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
