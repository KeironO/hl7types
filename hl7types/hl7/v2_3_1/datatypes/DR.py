"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: DR
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class DR(HL7Composite):
    """Date/time range (S2.8.14).

    Attributes
    ----------
    dr_1 : TS | None
        DR.1 (opt) - range start date/time (TS)

    dr_2 : TS | None
        DR.2 (opt) - range end date/time (TS)
    """

    datatype_id = 'DR'
    version = '2.3.1'

    dr_1: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dr_1",
            "range_start_date_time",
            "DR.1",
        ),
        serialization_alias="DR.1",
        title="range start date/time",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dr_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dr_2",
            "range_end_date_time",
            "DR.2",
        ),
        serialization_alias="DR.2",
        title="range end date/time",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
