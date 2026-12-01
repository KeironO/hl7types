"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_PEN
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CM_PEN(HL7Composite):
    """Penalty.

    Attributes
    ----------
    cm_pen_1 : str | None
        CM_PEN.1 (opt) - penalty type (IS)

    cm_pen_2 : str | None
        CM_PEN.2 (opt) - penalty amount (NM)
    """

    datatype_id = 'CM_PEN'
    version = '2.3'

    cm_pen_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pen_1",
            "penalty_type",
            "CM_PEN.1",
        ),
        serialization_alias="CM_PEN.1",
        title="penalty type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pen_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pen_2",
            "penalty_amount",
            "CM_PEN.2",
        ),
        serialization_alias="CM_PEN.2",
        title="penalty amount",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_pen_2", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
