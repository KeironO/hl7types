"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: CP
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CE import CE
from .MO import MO

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CP(HL7Composite):
    """Composite price (S2.8.9).

    Attributes
    ----------
    cp_1 : MO | None
        CP.1 (opt) - price (MO)

    cp_2 : str | None
        CP.2 (opt) - price type (ID)

    cp_3 : str | None
        CP.3 (opt) - from value (NM)

    cp_4 : str | None
        CP.4 (opt) - to value (NM)

    cp_5 : CE | None
        CP.5 (opt) - range units (CE)

    cp_6 : str | None
        CP.6 (opt) - range type (ID)
    """

    datatype_id = 'CP'
    version = '2.3.1'

    cp_1: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cp_1",
            "price",
            "CP.1",
        ),
        serialization_alias="CP.1",
        title="price",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cp_2",
            "price_type",
            "CP.2",
        ),
        serialization_alias="CP.2",
        title="price type",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cp_3",
            "from_value",
            "CP.3",
        ),
        serialization_alias="CP.3",
        title="from value",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cp_4",
            "to_value",
            "CP.4",
        ),
        serialization_alias="CP.4",
        title="to value",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cp_5",
            "range_units",
            "CP.5",
        ),
        serialization_alias="CP.5",
        title="range units",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cp_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cp_6",
            "range_type",
            "CP.6",
        ),
        serialization_alias="CP.6",
        title="range type",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cp_3", "cp_4", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
