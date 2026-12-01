"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_RMC
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CM_RMC(HL7Composite):
    """Room coverage.

    Attributes
    ----------
    cm_rmc_1 : str | None
        CM_RMC.1 (opt) - room type (ID)

    cm_rmc_2 : str | None
        CM_RMC.2 (opt) - amount type (ID)

    cm_rmc_3 : str | None
        CM_RMC.3 (opt) - coverage amount (NM)
    """

    datatype_id = 'CM_RMC'
    version = '2.2'

    cm_rmc_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rmc_1",
            "room_type",
            "CM_RMC.1",
        ),
        serialization_alias="CM_RMC.1",
        title="room type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rmc_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rmc_2",
            "amount_type",
            "CM_RMC.2",
        ),
        serialization_alias="CM_RMC.2",
        title="amount type",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rmc_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rmc_3",
            "coverage_amount",
            "CM_RMC.3",
        ),
        serialization_alias="CM_RMC.3",
        title="coverage amount",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_rmc_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
