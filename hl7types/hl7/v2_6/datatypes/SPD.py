"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: SPD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class SPD(HL7Composite):
    """Specialty description (S2.A.71).

    Attributes
    ----------
    spd_1 : str
        SPD.1 (req) - Specialty Name (ST)

    spd_2 : str | None
        SPD.2 (opt) - Governing Board (ST)

    spd_3 : str | None
        SPD.3 (opt) - Eligible or Certified (ID)

    spd_4 : str | None
        SPD.4 (opt) - Date of Certification (DT)
    """

    datatype_id = 'SPD'
    version = '2.6'

    spd_1: str = Field(
        max_length=50,
        validation_alias=AliasChoices(
            "spd_1",
            "specialty_name",
            "SPD.1",
        ),
        serialization_alias="SPD.1",
        title="Specialty Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    spd_2: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "spd_2",
            "governing_board",
            "SPD.2",
        ),
        serialization_alias="SPD.2",
        title="Governing Board",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    spd_3: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "spd_3",
            "eligible_or_certified",
            "SPD.3",
        ),
        serialization_alias="SPD.3",
        title="Eligible or Certified",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    spd_4: Optional[str] = Field(
        default=None,
        max_length=8,
        validation_alias=AliasChoices(
            "spd_4",
            "date_of_certification",
            "SPD.4",
        ),
        serialization_alias="SPD.4",
        title="Date of Certification",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("spd_4", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
