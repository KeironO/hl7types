"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_DLT
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CM_DLT(HL7Composite):
    """Delta check.

    Attributes
    ----------
    cm_dlt_1 : str | None
        CM_DLT.1 (opt) - Range (CM)

    cm_dlt_2 : str | None
        CM_DLT.2 (opt) - numeric threshold (NM)

    cm_dlt_3 : str | None
        CM_DLT.3 (opt) - change (ST)

    cm_dlt_4 : str | None
        CM_DLT.4 (opt) - length of time-days (NM)
    """

    datatype_id = 'CM_DLT'
    version = '2.3'

    cm_dlt_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_dlt_1",
            "range",
            "CM_DLT.1",
        ),
        serialization_alias="CM_DLT.1",
        title="Range",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_dlt_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_dlt_2",
            "numeric_threshold",
            "CM_DLT.2",
        ),
        serialization_alias="CM_DLT.2",
        title="numeric threshold",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_dlt_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_dlt_3",
            "change",
            "CM_DLT.3",
        ),
        serialization_alias="CM_DLT.3",
        title="change",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_dlt_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_dlt_4",
            "length_of_time_days",
            "CM_DLT.4",
        ),
        serialization_alias="CM_DLT.4",
        title="length of time-days",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_dlt_2", "cm_dlt_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
