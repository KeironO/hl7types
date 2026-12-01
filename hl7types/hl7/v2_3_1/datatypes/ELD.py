"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ELD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CE import CE

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class ELD(HL7Composite):
    """Error (S2).

    Attributes
    ----------
    eld_1 : str | None
        ELD.1 (opt) - segment ID (ST)

    eld_2 : str | None
        ELD.2 (opt) - sequence (NM)

    eld_3 : str | None
        ELD.3 (opt) - field position (NM)

    eld_4 : CE | None
        ELD.4 (opt) - code identifying error (CE)
    """

    datatype_id = 'ELD'
    version = '2.3.1'

    eld_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eld_1",
            "segment_id",
            "ELD.1",
        ),
        serialization_alias="ELD.1",
        title="segment ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eld_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eld_2",
            "sequence",
            "ELD.2",
        ),
        serialization_alias="ELD.2",
        title="sequence",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eld_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eld_3",
            "field_position",
            "ELD.3",
        ),
        serialization_alias="ELD.3",
        title="field position",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eld_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eld_4",
            "code_identifying_error",
            "ELD.4",
        ),
        serialization_alias="ELD.4",
        title="code identifying error",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("eld_2", "eld_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
