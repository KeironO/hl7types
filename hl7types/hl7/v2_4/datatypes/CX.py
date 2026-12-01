"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: CX
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .HD import HD

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class CX(HL7Composite):
    """Extended composite id with check digit (S2.9.12).

    Attributes
    ----------
    cx_1 : str | None
        CX.1 (opt) - ID (ST)

    cx_2 : str | None
        CX.2 (opt) - check digit (ST) (ST)

    cx_3 : str | None
        CX.3 (opt) - code identifying the check digit scheme employed (ID)

    cx_4 : HD | None
        CX.4 (opt) - assigning authority (HD)

    cx_5 : str | None
        CX.5 (opt) - identifier type code (ID) (ID)

    cx_6 : HD | None
        CX.6 (opt) - assigning facility (HD)

    cx_7 : str | None
        CX.7 (opt) - effective date (DT) (DT)

    cx_8 : str | None
        CX.8 (opt) - expiration date (DT)
    """

    datatype_id = 'CX'
    version = '2.4'

    cx_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_1",
            "id",
            "CX.1",
        ),
        serialization_alias="CX.1",
        title="ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_2",
            "check_digit_st",
            "CX.2",
        ),
        serialization_alias="CX.2",
        title="check digit (ST)",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_3",
            "code_identifying_the_check_digit_scheme_employed",
            "CX.3",
        ),
        serialization_alias="CX.3",
        title="code identifying the check digit scheme employed",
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
        title="assigning authority",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_5",
            "identifier_type_code_id",
            "CX.5",
        ),
        serialization_alias="CX.5",
        title="identifier type code (ID)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_6: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_6",
            "assigning_facility",
            "CX.6",
        ),
        serialization_alias="CX.6",
        title="assigning facility",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cx_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cx_7",
            "effective_date_dt",
            "CX.7",
        ),
        serialization_alias="CX.7",
        title="effective date (DT)",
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
        title="expiration date",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cx_7", "cx_8", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
