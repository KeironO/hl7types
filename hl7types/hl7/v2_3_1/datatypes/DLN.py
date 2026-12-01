"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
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
    """Driver's license number (S2.8.13).

    Attributes
    ----------
    dln_1 : str | None
        DLN.1 (opt) - Driver´s License Number (ST)

    dln_2 : str | None
        DLN.2 (opt) - Issuing State, province, country (IS)

    dln_3 : str | None
        DLN.3 (opt) - expiration date (DT)
    """

    datatype_id = 'DLN'
    version = '2.3.1'

    dln_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dln_1",
            "driver_s_license_number",
            "DLN.1",
        ),
        serialization_alias="DLN.1",
        title="Driver´s License Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dln_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dln_2",
            "issuing_state_province_country",
            "DLN.2",
        ),
        serialization_alias="DLN.2",
        title="Issuing State, province, country",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dln_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dln_3",
            "expiration_date",
            "DLN.3",
        ),
        serialization_alias="DLN.3",
        title="expiration date",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dln_3", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
