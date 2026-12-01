"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: RDT
Type: Segment
"""
from __future__ import annotations

from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment


class RDT(HL7Segment):
    """Table Row Data (S2.24.19).

    Attributes
    ----------
    rdt_1 : str
        RDT.1 - Column value (*) R S2.24.19.1
    """

    segment_id = 'RDT'
    version = '2.3'

    rdt_1: str = Field(
        validation_alias=AliasChoices(
            "rdt_1",
            "column_value",
            "RDT.1",
        ),
        serialization_alias="RDT.1",
        title="Column value",
        description="R | Item #00703",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": '*', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
