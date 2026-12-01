"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OCD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CNE import CNE

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class OCD(HL7Composite):
    """Occurrence code and date (S2.A.1.49).

    Attributes
    ----------
    ocd_1 : CNE | None
        OCD.1 (opt) - Occurrence Code (CNE)

    ocd_2 : str | None
        OCD.2 (opt) - Occurrence Date (DT)
    """

    datatype_id = 'OCD'
    version = '2.5.1'

    ocd_1: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ocd_1",
            "occurrence_code",
            "OCD.1",
        ),
        serialization_alias="OCD.1",
        title="Occurrence Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ocd_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ocd_2",
            "occurrence_date",
            "OCD.2",
        ),
        serialization_alias="OCD.2",
        title="Occurrence Date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("ocd_2", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
