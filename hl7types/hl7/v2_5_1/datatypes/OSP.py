"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OSP
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CNE import CNE

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class OSP(HL7Composite):
    """Occurrence span code and date (S2.A.1.51).

    Attributes
    ----------
    osp_1 : CNE | None
        OSP.1 (opt) - Occurrence Span Code (CNE)

    osp_2 : str | None
        OSP.2 (opt) - Occurrence Span Start Date (DT)

    osp_3 : str | None
        OSP.3 (opt) - Occurrence Span Stop Date (DT)
    """

    datatype_id = 'OSP'
    version = '2.5.1'

    osp_1: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "osp_1",
            "occurrence_span_code",
            "OSP.1",
        ),
        serialization_alias="OSP.1",
        title="Occurrence Span Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    osp_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "osp_2",
            "occurrence_span_start_date",
            "OSP.2",
        ),
        serialization_alias="OSP.2",
        title="Occurrence Span Start Date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    osp_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "osp_3",
            "occurrence_span_stop_date",
            "OSP.3",
        ),
        serialization_alias="OSP.3",
        title="Occurrence Span Stop Date",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("osp_2", "osp_3", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
