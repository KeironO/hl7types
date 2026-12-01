"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PT
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class PT(HL7Composite):
    """Processing type (S2.8.31).

    Attributes
    ----------
    pt_1 : str | None
        PT.1 (opt) - processing ID (ID)

    pt_2 : str | None
        PT.2 (opt) - processing mode (ID)
    """

    datatype_id = 'PT'
    version = '2.3.1'

    pt_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pt_1",
            "processing_id",
            "PT.1",
        ),
        serialization_alias="PT.1",
        title="processing ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pt_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pt_2",
            "processing_mode",
            "PT.2",
        ),
        serialization_alias="PT.2",
        title="processing mode",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
