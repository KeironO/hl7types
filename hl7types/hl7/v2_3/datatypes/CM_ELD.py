"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_ELD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CE import CE

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CM_ELD(HL7Composite):
    """Error (S2).

    Attributes
    ----------
    cm_eld_1 : str | None
        CM_ELD.1 (opt) - segment ID (ST)

    cm_eld_2 : str | None
        CM_ELD.2 (opt) - sequence (NM)

    cm_eld_3 : str | None
        CM_ELD.3 (opt) - field position (NM)

    cm_eld_4 : CE | None
        CM_ELD.4 (opt) - code identifying error (CE)
    """

    datatype_id = 'CM_ELD'
    version = '2.3'

    cm_eld_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_eld_1",
            "segment_id",
            "CM_ELD.1",
        ),
        serialization_alias="CM_ELD.1",
        title="segment ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_eld_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_eld_2",
            "sequence",
            "CM_ELD.2",
        ),
        serialization_alias="CM_ELD.2",
        title="sequence",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_eld_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_eld_3",
            "field_position",
            "CM_ELD.3",
        ),
        serialization_alias="CM_ELD.3",
        title="field position",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_eld_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_eld_4",
            "code_identifying_error",
            "CM_ELD.4",
        ),
        serialization_alias="CM_ELD.4",
        title="code identifying error",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_eld_2", "cm_eld_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
