"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: SRT
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class SRT(HL7Composite):
    """Sort order (S2.A.74).

    Attributes
    ----------
    srt_1 : str
        SRT.1 (req) - Sort-by Field (ST)

    srt_2 : str | None
        SRT.2 (opt) - Sequencing (ID)
    """

    datatype_id = 'SRT'
    version = '2.8.1'

    srt_1: str = Field(
        max_length=12,
        validation_alias=AliasChoices(
            "srt_1",
            "sort_by_field",
            "SRT.1",
        ),
        serialization_alias="SRT.1",
        title="Sort-by Field",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    srt_2: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "srt_2",
            "sequencing",
            "SRT.2",
        ),
        serialization_alias="SRT.2",
        title="Sequencing",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
