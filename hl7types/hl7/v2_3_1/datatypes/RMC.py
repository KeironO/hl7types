"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RMC
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class RMC(HL7Composite):
    """Room coverage (S6.4.7.28).

    Attributes
    ----------
    rmc_1 : str | None
        RMC.1 (opt) - room type (IS)

    rmc_2 : str | None
        RMC.2 (opt) - amount type (IS)

    rmc_3 : str | None
        RMC.3 (opt) - coverage amount (NM)
    """

    datatype_id = 'RMC'
    version = '2.3.1'

    rmc_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rmc_1",
            "room_type",
            "RMC.1",
        ),
        serialization_alias="RMC.1",
        title="room type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rmc_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rmc_2",
            "amount_type",
            "RMC.2",
        ),
        serialization_alias="RMC.2",
        title="amount type",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rmc_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rmc_3",
            "coverage_amount",
            "RMC.3",
        ),
        serialization_alias="RMC.3",
        title="coverage amount",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("rmc_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
