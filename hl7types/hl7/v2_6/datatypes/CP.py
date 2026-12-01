"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: CP
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CWE import CWE
from .MO import MO

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CP(HL7Composite):
    """Composite price (S2.A.10).

    Attributes
    ----------
    cp_1 : MO
        CP.1 (req) - Price (MO)

    cp_2 : str | None
        CP.2 (opt) - Price Type (ID)

    cp_3 : str | None
        CP.3 (opt) - From Value (NM)

    cp_4 : str | None
        CP.4 (opt) - To Value (NM)

    cp_5 : CWE | None
        CP.5 (opt) - Range Units (CWE)

    cp_6 : str | None
        CP.6 (opt) - Range Type (ID)
    """

    datatype_id = 'CP'
    version = '2.6'

    cp_1: MO = Field(
        validation_alias=AliasChoices(
            "cp_1",
            "price",
            "CP.1",
        ),
        serialization_alias="CP.1",
        title="Price",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'MO', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    cp_2: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "cp_2",
            "price_type",
            "CP.2",
        ),
        serialization_alias="CP.2",
        title="Price Type",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_3: Optional[str] = Field(
        default=None,
        max_length=16,
        validation_alias=AliasChoices(
            "cp_3",
            "from_value",
            "CP.3",
        ),
        serialization_alias="CP.3",
        title="From Value",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_4: Optional[str] = Field(
        default=None,
        max_length=16,
        validation_alias=AliasChoices(
            "cp_4",
            "to_value",
            "CP.4",
        ),
        serialization_alias="CP.4",
        title="To Value",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_5: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cp_5",
            "range_units",
            "CP.5",
        ),
        serialization_alias="CP.5",
        title="Range Units",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_6: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "cp_6",
            "range_type",
            "CP.6",
        ),
        serialization_alias="CP.6",
        title="Range Type",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cp_3", "cp_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
