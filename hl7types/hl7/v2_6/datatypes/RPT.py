"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: RPT
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CWE import CWE

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class RPT(HL7Composite):
    """Repeat pattern (S2.A.66).

    Attributes
    ----------
    rpt_1 : CWE
        RPT.1 (req) - Repeat Pattern Code (CWE)

    rpt_2 : str | None
        RPT.2 (opt) - Calendar Alignment (ID)

    rpt_3 : str | None
        RPT.3 (opt) - Phase Range Begin Value (NM)

    rpt_4 : str | None
        RPT.4 (opt) - Phase Range End Value (NM)

    rpt_5 : str | None
        RPT.5 (opt) - Period Quantity (NM)

    rpt_6 : str | None
        RPT.6 (opt) - Period Units (IS)

    rpt_7 : str | None
        RPT.7 (opt) - Institution Specified Time (ID)

    rpt_8 : str | None
        RPT.8 (opt) - Event (ID)

    rpt_9 : str | None
        RPT.9 (opt) - Event Offset Quantity (NM)

    rpt_10 : str | None
        RPT.10 (opt) - Event Offset Units (IS)

    rpt_11 : str | None
        RPT.11 (opt) - General Timing Specification (GTS)
    """

    datatype_id = 'RPT'
    version = '2.6'

    rpt_1: CWE = Field(
        validation_alias=AliasChoices(
            "rpt_1",
            "repeat_pattern_code",
            "RPT.1",
        ),
        serialization_alias="RPT.1",
        title="Repeat Pattern Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rpt_2: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "rpt_2",
            "calendar_alignment",
            "RPT.2",
        ),
        serialization_alias="RPT.2",
        title="Calendar Alignment",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_3: Optional[str] = Field(
        default=None,
        max_length=10,
        validation_alias=AliasChoices(
            "rpt_3",
            "phase_range_begin_value",
            "RPT.3",
        ),
        serialization_alias="RPT.3",
        title="Phase Range Begin Value",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_4: Optional[str] = Field(
        default=None,
        max_length=10,
        validation_alias=AliasChoices(
            "rpt_4",
            "phase_range_end_value",
            "RPT.4",
        ),
        serialization_alias="RPT.4",
        title="Phase Range End Value",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_5: Optional[str] = Field(
        default=None,
        max_length=10,
        validation_alias=AliasChoices(
            "rpt_5",
            "period_quantity",
            "RPT.5",
        ),
        serialization_alias="RPT.5",
        title="Period Quantity",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_6: Optional[str] = Field(
        default=None,
        max_length=10,
        validation_alias=AliasChoices(
            "rpt_6",
            "period_units",
            "RPT.6",
        ),
        serialization_alias="RPT.6",
        title="Period Units",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_7: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "rpt_7",
            "institution_specified_time",
            "RPT.7",
        ),
        serialization_alias="RPT.7",
        title="Institution Specified Time",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_8: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "rpt_8",
            "event",
            "RPT.8",
        ),
        serialization_alias="RPT.8",
        title="Event",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_9: Optional[str] = Field(
        default=None,
        max_length=10,
        validation_alias=AliasChoices(
            "rpt_9",
            "event_offset_quantity",
            "RPT.9",
        ),
        serialization_alias="RPT.9",
        title="Event Offset Quantity",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_10: Optional[str] = Field(
        default=None,
        max_length=10,
        validation_alias=AliasChoices(
            "rpt_10",
            "event_offset_units",
            "RPT.10",
        ),
        serialization_alias="RPT.10",
        title="Event Offset Units",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rpt_11: Optional[str] = Field(
        default=None,
        max_length=200,
        validation_alias=AliasChoices(
            "rpt_11",
            "general_timing_specification",
            "RPT.11",
        ),
        serialization_alias="RPT.11",
        title="General Timing Specification",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'GTS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("rpt_3", "rpt_4", "rpt_5", "rpt_9", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
