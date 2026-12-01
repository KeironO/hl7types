"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: AUI
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class AUI(HL7Composite):
    """Authorization information.

    Attributes
    ----------
    aui_1 : str | None
        AUI.1 (opt) - authorization number (ST)

    aui_2 : TS | None
        AUI.2 (opt) - date (TS)

    aui_3 : str | None
        AUI.3 (opt) - source (ST)
    """

    datatype_id = 'AUI'
    version = '2.3.1'

    aui_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aui_1",
            "authorization_number",
            "AUI.1",
        ),
        serialization_alias="AUI.1",
        title="authorization number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aui_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aui_2",
            "date",
            "AUI.2",
        ),
        serialization_alias="AUI.2",
        title="date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aui_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aui_3",
            "source",
            "AUI.3",
        ),
        serialization_alias="AUI.3",
        title="source",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
