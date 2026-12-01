"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: DSP
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

_RE_SI = re.compile(r'\d*')


class DSP(HL7Segment):
    """Display data segment (S2.24.9).

    Attributes
    ----------
    dsp_1 : str | None
        DSP.1 - Set ID - Display Data (SI) O S2.24.9.1

    dsp_2 : str | None
        DSP.2 - Display Level (SI) O S2.24.9.2

    dsp_3 : str
        DSP.3 - Data Line (TX) R S2.24.9.3

    dsp_4 : str | None
        DSP.4 - Logical Break Point (ST) O S2.24.9.4

    dsp_5 : str | None
        DSP.5 - Result ID (TX) O S2.24.9.5
    """

    segment_id = 'DSP'
    version = '2.3'

    dsp_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dsp_1",
            "set_id_display_data",
            "DSP.1",
        ),
        serialization_alias="DSP.1",
        title="Set ID - Display Data",
        description="O | Item #00061 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dsp_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dsp_2",
            "display_level",
            "DSP.2",
        ),
        serialization_alias="DSP.2",
        title="Display Level",
        description="O | Item #00062 | LEN:4",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'SI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dsp_3: str = Field(
        validation_alias=AliasChoices(
            "dsp_3",
            "data_line",
            "DSP.3",
        ),
        serialization_alias="DSP.3",
        title="Data Line",
        description="R | Item #00063",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    dsp_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dsp_4",
            "logical_break_point",
            "DSP.4",
        ),
        serialization_alias="DSP.4",
        title="Logical Break Point",
        description="O | Item #00064 | LEN:2",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dsp_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dsp_5",
            "result_id",
            "DSP.5",
        ),
        serialization_alias="DSP.5",
        title="Result ID",
        description="O | Item #00065",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dsp_1", "dsp_2", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    model_config = ConfigDict(populate_by_name=True)
