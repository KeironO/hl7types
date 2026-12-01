"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: DDI
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .MO import MO

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class DDI(HL7Composite):
    """Daily deductible information (S2.A.1.15).

    Attributes
    ----------
    ddi_1 : str | None
        DDI.1 (opt) - Delay Days (NM)

    ddi_2 : MO | None
        DDI.2 (opt) - Monetary Amount (MO)

    ddi_3 : str | None
        DDI.3 (opt) - Number of Days (NM)
    """

    datatype_id = 'DDI'
    version = '2.5.1'

    ddi_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ddi_1",
            "delay_days",
            "DDI.1",
        ),
        serialization_alias="DDI.1",
        title="Delay Days",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ddi_2: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ddi_2",
            "monetary_amount",
            "DDI.2",
        ),
        serialization_alias="DDI.2",
        title="Monetary Amount",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ddi_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ddi_3",
            "number_of_days",
            "DDI.3",
        ),
        serialization_alias="DDI.3",
        title="Number of Days",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("ddi_1", "ddi_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
