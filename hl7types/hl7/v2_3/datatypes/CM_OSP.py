"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_OSP
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CE import CE

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class CM_OSP(HL7Composite):
    """Occurence span (S6.5.11.8).

    Attributes
    ----------
    cm_osp_1 : CE | None
        CM_OSP.1 (opt) - occurrence span code (CE)

    cm_osp_2 : str | None
        CM_OSP.2 (opt) - occurrence span start date (DT)

    cm_osp_3 : str | None
        CM_OSP.3 (opt) - occurrence span stop date (DT)
    """

    datatype_id = 'CM_OSP'
    version = '2.3'

    cm_osp_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_osp_1",
            "occurrence_span_code",
            "CM_OSP.1",
        ),
        serialization_alias="CM_OSP.1",
        title="occurrence span code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_osp_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_osp_2",
            "occurrence_span_start_date",
            "CM_OSP.2",
        ),
        serialization_alias="CM_OSP.2",
        title="occurrence span start date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_osp_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_osp_3",
            "occurrence_span_stop_date",
            "CM_OSP.3",
        ),
        serialization_alias="CM_OSP.3",
        title="occurrence span stop date",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_osp_2", "cm_osp_3", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
