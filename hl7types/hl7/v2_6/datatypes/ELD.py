"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: ELD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CWE import CWE

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class ELD(HL7Composite):
    """Error location and description (S2.A.27).

    Attributes
    ----------
    eld_1 : str | None
        ELD.1 (opt) - Segment ID (ST)

    eld_2 : str | None
        ELD.2 (opt) - Segment Sequence (NM)

    eld_3 : str | None
        ELD.3 (opt) - Field Position (NM)

    eld_4 : CWE | None
        ELD.4 (opt) - Code Identifying Error (CWE)
    """

    datatype_id = 'ELD'
    version = '2.6'

    eld_1: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "eld_1",
            "segment_id",
            "ELD.1",
        ),
        serialization_alias="ELD.1",
        title="Segment ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eld_2: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "eld_2",
            "segment_sequence",
            "ELD.2",
        ),
        serialization_alias="ELD.2",
        title="Segment Sequence",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eld_3: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "eld_3",
            "field_position",
            "ELD.3",
        ),
        serialization_alias="ELD.3",
        title="Field Position",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eld_4: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eld_4",
            "code_identifying_error",
            "ELD.4",
        ),
        serialization_alias="ELD.4",
        title="Code Identifying Error",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("eld_2", "eld_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
