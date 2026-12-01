"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: DSC
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment


class DSC(HL7Segment):
    """Continuation Pointer (S2.15.4).

    Attributes
    ----------
    dsc_1 : str | None
        DSC.1 - Continuation Pointer (ST) O S2.15.4.1

    dsc_2 : str | None
        DSC.2 - Continuation Style (ID) O S2.15.4.2 | 0398 - Continuation style code
    """

    segment_id = 'DSC'
    version = '2.5.1'

    dsc_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dsc_1",
            "continuation_pointer",
            "DSC.1",
        ),
        serialization_alias="DSC.1",
        title="Continuation Pointer",
        description="O | Item #00014 | LEN:180",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dsc_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dsc_2",
            "continuation_style",
            "DSC.2",
        ),
        serialization_alias="DSC.2",
        title="Continuation Style",
        description=(
            "O | Item #01354 | Table 0398 - Continuation style code | LEN:1"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
