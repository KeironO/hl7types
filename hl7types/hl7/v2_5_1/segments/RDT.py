"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RDT
Type: Segment
"""
from __future__ import annotations

from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment


class RDT(HL7Segment):
    """Table Row Data (S5.5.8).

    Attributes
    ----------
    rdt_1 : str
        RDT.1 - Column Value (var) R S5.5.8.1
    """

    segment_id = 'RDT'
    version = '2.5.1'

    rdt_1: str = Field(
        validation_alias=AliasChoices(
            "rdt_1",
            "column_value",
            "RDT.1",
        ),
        serialization_alias="RDT.1",
        title="Column Value",
        description="R | Item #00703",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'var', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
