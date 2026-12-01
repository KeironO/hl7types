"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: SN
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class SN(HL7Composite):
    """Structured numeric (S2.A.70).

    Attributes
    ----------
    sn_1 : str | None
        SN.1 (opt) - Comparator (ST)

    sn_2 : str | None
        SN.2 (opt) - Num1 (NM)

    sn_3 : str | None
        SN.3 (opt) - Separator/Suffix (ST)

    sn_4 : str | None
        SN.4 (opt) - Num2 (NM)
    """

    datatype_id = 'SN'
    version = '2.6'

    sn_1: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "sn_1",
            "comparator",
            "SN.1",
        ),
        serialization_alias="SN.1",
        title="Comparator",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sn_2: Optional[str] = Field(
        default=None,
        max_length=15,
        validation_alias=AliasChoices(
            "sn_2",
            "num1",
            "SN.2",
        ),
        serialization_alias="SN.2",
        title="Num1",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sn_3: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "sn_3",
            "separator_suffix",
            "SN.3",
        ),
        serialization_alias="SN.3",
        title="Separator/Suffix",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sn_4: Optional[str] = Field(
        default=None,
        max_length=15,
        validation_alias=AliasChoices(
            "sn_4",
            "num2",
            "SN.4",
        ),
        serialization_alias="SN.4",
        title="Num2",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("sn_2", "sn_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
