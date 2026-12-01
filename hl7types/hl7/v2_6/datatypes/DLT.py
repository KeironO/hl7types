"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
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
    """Delta (S2.A.19).

    Attributes
    ----------
    dlt_1 : NR | None
        DLT.1 (opt) - Normal Range (NR)

    dlt_2 : str | None
        DLT.2 (opt) - Numeric Threshold (NM)

    dlt_3 : str | None
        DLT.3 (opt) - Change Computation (ID)

    dlt_4 : str | None
        DLT.4 (opt) - Days Retained (NM)
    """

    datatype_id = 'DLT'
    version = '2.6'

    dlt_1: Optional[NR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dlt_1",
            "normal_range",
            "DLT.1",
        ),
        serialization_alias="DLT.1",
        title="Normal Range",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dlt_2: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "dlt_2",
            "numeric_threshold",
            "DLT.2",
        ),
        serialization_alias="DLT.2",
        title="Numeric Threshold",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dlt_3: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "dlt_3",
            "change_computation",
            "DLT.3",
        ),
        serialization_alias="DLT.3",
        title="Change Computation",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dlt_4: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "dlt_4",
            "days_retained",
            "DLT.4",
        ),
        serialization_alias="DLT.4",
        title="Days Retained",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dlt_2", "dlt_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
