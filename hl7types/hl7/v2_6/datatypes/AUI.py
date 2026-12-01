"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: AUI
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class AUI(HL7Composite):
    """Authorization information (S2.A.2).

    Attributes
    ----------
    aui_1 : str | None
        AUI.1 (opt) - Authorization Number (ST)

    aui_2 : str | None
        AUI.2 (opt) - Date (DT)

    aui_3 : str | None
        AUI.3 (opt) - Source (ST)
    """

    datatype_id = 'AUI'
    version = '2.6'

    aui_1: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "aui_1",
            "authorization_number",
            "AUI.1",
        ),
        serialization_alias="AUI.1",
        title="Authorization Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aui_2: Optional[str] = Field(
        default=None,
        max_length=8,
        validation_alias=AliasChoices(
            "aui_2",
            "date",
            "AUI.2",
        ),
        serialization_alias="AUI.2",
        title="Date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aui_3: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "aui_3",
            "source",
            "AUI.3",
        ),
        serialization_alias="AUI.3",
        title="Source",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("aui_2", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
