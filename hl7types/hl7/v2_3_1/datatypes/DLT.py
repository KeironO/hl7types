"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: DLT
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .NR import NR

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class DLT(HL7Composite):
    """Delta check.

    Attributes
    ----------
    dlt_1 : NR | None
        DLT.1 (opt) - Range (NR)

    dlt_2 : str | None
        DLT.2 (opt) - numeric threshold (NM)

    dlt_3 : str | None
        DLT.3 (opt) - change computation (ST)

    dlt_4 : str | None
        DLT.4 (opt) - length of time-days (NM)
    """

    datatype_id = 'DLT'
    version = '2.3.1'

    dlt_1: Optional[NR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dlt_1",
            "range",
            "DLT.1",
        ),
        serialization_alias="DLT.1",
        title="Range",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dlt_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dlt_2",
            "numeric_threshold",
            "DLT.2",
        ),
        serialization_alias="DLT.2",
        title="numeric threshold",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dlt_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dlt_3",
            "change_computation",
            "DLT.3",
        ),
        serialization_alias="DLT.3",
        title="change computation",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dlt_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dlt_4",
            "length_of_time_days",
            "DLT.4",
        ),
        serialization_alias="DLT.4",
        title="length of time-days",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dlt_2", "dlt_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
