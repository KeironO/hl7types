"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: MO
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class MO(HL7Composite):
    """Money (S2.A.41).

    Attributes
    ----------
    mo_1 : str | None
        MO.1 (opt) - Quantity (NM)

    mo_2 : str | None
        MO.2 (opt) - Denomination (ID)
    """

    datatype_id = 'MO'
    version = '2.6'

    mo_1: Optional[str] = Field(
        default=None,
        max_length=16,
        validation_alias=AliasChoices(
            "mo_1",
            "quantity",
            "MO.1",
        ),
        serialization_alias="MO.1",
        title="Quantity",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mo_2: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "mo_2",
            "denomination",
            "MO.2",
        ),
        serialization_alias="MO.2",
        title="Denomination",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("mo_1", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
