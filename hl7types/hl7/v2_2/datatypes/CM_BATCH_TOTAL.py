"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_BATCH_TOTAL
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CM_BATCH_TOTAL(HL7Composite):
    """Cm for batch totals.

    Attributes
    ----------
    cm_batch_total_1 : str | None
        CM_BATCH_TOTAL.1 (opt) - Batch total 1 (NM)

    cm_batch_total_2 : str | None
        CM_BATCH_TOTAL.2 (opt) - Batch total 2 (NM)
    """

    datatype_id = 'CM_BATCH_TOTAL'
    version = '2.2'

    cm_batch_total_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_batch_total_1",
            "batch_total_1",
            "CM_BATCH_TOTAL.1",
        ),
        serialization_alias="CM_BATCH_TOTAL.1",
        title="Batch total 1",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_batch_total_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_batch_total_2",
            "batch_total_2",
            "CM_BATCH_TOTAL.2",
        ),
        serialization_alias="CM_BATCH_TOTAL.2",
        title="Batch total 2",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_batch_total_1", "cm_batch_total_2", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
