"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MOP
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class MOP(HL7Composite):
    """Money or percentage (S2.A.1.43).

    Attributes
    ----------
    mop_1 : str | None
        MOP.1 (opt) - Money or Percentage Indicator (ID)

    mop_2 : str | None
        MOP.2 (opt) - Money or Percentage Quantity (NM)

    mop_3 : str | None
        MOP.3 (opt) - Currency Denomination (ID)
    """

    datatype_id = 'MOP'
    version = '2.5.1'

    mop_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mop_1",
            "money_or_percentage_indicator",
            "MOP.1",
        ),
        serialization_alias="MOP.1",
        title="Money or Percentage Indicator",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mop_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mop_2",
            "money_or_percentage_quantity",
            "MOP.2",
        ),
        serialization_alias="MOP.2",
        title="Money or Percentage Quantity",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mop_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mop_3",
            "currency_denomination",
            "MOP.3",
        ),
        serialization_alias="MOP.3",
        title="Currency Denomination",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("mop_2", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
