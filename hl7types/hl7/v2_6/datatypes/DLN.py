"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: DLN
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class DLN(HL7Composite):
    """Driver's license number (S2.A.18).

    Attributes
    ----------
    dln_1 : str
        DLN.1 (req) - License Number (ST)

    dln_2 : str | None
        DLN.2 (opt) - Issuing State, Province, Country (IS)

    dln_3 : str | None
        DLN.3 (opt) - Expiration Date (DT)
    """

    datatype_id = 'DLN'
    version = '2.6'

    dln_1: str = Field(
        max_length=20,
        validation_alias=AliasChoices(
            "dln_1",
            "license_number",
            "DLN.1",
        ),
        serialization_alias="DLN.1",
        title="License Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    dln_2: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "dln_2",
            "issuing_state_province_country",
            "DLN.2",
        ),
        serialization_alias="DLN.2",
        title="Issuing State, Province, Country",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dln_3: Optional[str] = Field(
        default=None,
        max_length=8,
        validation_alias=AliasChoices(
            "dln_3",
            "expiration_date",
            "DLN.3",
        ),
        serialization_alias="DLN.3",
        title="Expiration Date",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dln_3", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
