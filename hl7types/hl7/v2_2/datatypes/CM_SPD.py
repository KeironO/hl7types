"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_SPD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class CM_SPD(HL7Composite):
    """Specialty.

    Attributes
    ----------
    cm_spd_1 : str | None
        CM_SPD.1 (opt) - specialty name (ST)

    cm_spd_2 : str | None
        CM_SPD.2 (opt) - governing board (ST)

    cm_spd_3 : str | None
        CM_SPD.3 (opt) - eligible or certified (ID)

    cm_spd_4 : str | None
        CM_SPD.4 (opt) - date of certification (DT)
    """

    datatype_id = 'CM_SPD'
    version = '2.2'

    cm_spd_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_spd_1",
            "specialty_name",
            "CM_SPD.1",
        ),
        serialization_alias="CM_SPD.1",
        title="specialty name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_spd_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_spd_2",
            "governing_board",
            "CM_SPD.2",
        ),
        serialization_alias="CM_SPD.2",
        title="governing board",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_spd_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_spd_3",
            "eligible_or_certified",
            "CM_SPD.3",
        ),
        serialization_alias="CM_SPD.3",
        title="eligible or certified",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_spd_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_spd_4",
            "date_of_certification",
            "CM_SPD.4",
        ),
        serialization_alias="CM_SPD.4",
        title="date of certification",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_spd_4", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
