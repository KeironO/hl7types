"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: VH
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_TM = re.compile(r'([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?([+\-]\d{4})?')


class VH(HL7Composite):
    """Visiting hours (S2.A.80).

    Attributes
    ----------
    vh_1 : str | None
        VH.1 (opt) - Start Day Range (ID)

    vh_2 : str | None
        VH.2 (opt) - End Day Range (ID)

    vh_3 : str | None
        VH.3 (opt) - Start Hour Range (TM)

    vh_4 : str | None
        VH.4 (opt) - End Hour Range (TM)
    """

    datatype_id = 'VH'
    version = '2.6'

    vh_1: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "vh_1",
            "start_day_range",
            "VH.1",
        ),
        serialization_alias="VH.1",
        title="Start Day Range",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    vh_2: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "vh_2",
            "end_day_range",
            "VH.2",
        ),
        serialization_alias="VH.2",
        title="End Day Range",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    vh_3: Optional[str] = Field(
        default=None,
        max_length=16,
        validation_alias=AliasChoices(
            "vh_3",
            "start_hour_range",
            "VH.3",
        ),
        serialization_alias="VH.3",
        title="Start Hour Range",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    vh_4: Optional[str] = Field(
        default=None,
        max_length=16,
        validation_alias=AliasChoices(
            "vh_4",
            "end_hour_range",
            "VH.4",
        ),
        serialization_alias="VH.4",
        title="End Hour Range",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'TM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("vh_3", "vh_4", mode='before')
    @classmethod
    def _validate_tm(cls, v: str) -> str:
        if not _RE_TM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 time")
        return v

    model_config = ConfigDict(populate_by_name=True)
