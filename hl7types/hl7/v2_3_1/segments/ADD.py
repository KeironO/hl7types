"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ADD
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment


class ADD(HL7Segment):
    """ADD - addendum segment (S2.24.10).

    Attributes
    ----------
    add_1 : str | None
        ADD.1 - Addendum Continuation Pointer (ST) NA S2.24.10.1
    """

    segment_id = 'ADD'
    version = '2.3.1'

    add_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "add_1",
            "addendum_continuation_pointer",
            "ADD.1",
        ),
        serialization_alias="ADD.1",
        title="Addendum Continuation Pointer",
        description="NA | Item #00066 | LEN:65536",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
