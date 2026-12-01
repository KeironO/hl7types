"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_PTA
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CM_PTA(HL7Composite):
    """Policy type.

    Attributes
    ----------
    cm_pta_1 : str | None
        CM_PTA.1 (opt) - policy type (ID)

    cm_pta_2 : str | None
        CM_PTA.2 (opt) - amount class (ID)

    cm_pta_3 : str | None
        CM_PTA.3 (opt) - amount (NM)
    """

    datatype_id = 'CM_PTA'
    version = '2.2'

    cm_pta_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pta_1",
            "policy_type",
            "CM_PTA.1",
        ),
        serialization_alias="CM_PTA.1",
        title="policy type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pta_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pta_2",
            "amount_class",
            "CM_PTA.2",
        ),
        serialization_alias="CM_PTA.2",
        title="amount class",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pta_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pta_3",
            "amount",
            "CM_PTA.3",
        ),
        serialization_alias="CM_PTA.3",
        title="amount",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_pta_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
