"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: RI
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class RI(HL7Composite):
    """Repeat interval (S2.A.63).

    Attributes
    ----------
    ri_1 : str | None
        RI.1 (opt) - Repeat Pattern (IS)

    ri_2 : str | None
        RI.2 (opt) - Explicit Time Interval (ST)
    """

    datatype_id = 'RI'
    version = '2.6'

    ri_1: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "ri_1",
            "repeat_pattern",
            "RI.1",
        ),
        serialization_alias="RI.1",
        title="Repeat Pattern",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ri_2: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "ri_2",
            "explicit_time_interval",
            "RI.2",
        ),
        serialization_alias="RI.2",
        title="Explicit Time Interval",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
