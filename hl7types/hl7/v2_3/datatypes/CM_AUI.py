"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_AUI
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class CM_AUI(HL7Composite):
    """Authorization information.

    Attributes
    ----------
    cm_aui_1 : str | None
        CM_AUI.1 (opt) - authorization number (ST)

    cm_aui_2 : TS | None
        CM_AUI.2 (opt) - date (TS)

    cm_aui_3 : str | None
        CM_AUI.3 (opt) - source (ST)
    """

    datatype_id = 'CM_AUI'
    version = '2.3'

    cm_aui_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_aui_1",
            "authorization_number",
            "CM_AUI.1",
        ),
        serialization_alias="CM_AUI.1",
        title="authorization number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_aui_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_aui_2",
            "date",
            "CM_AUI.2",
        ),
        serialization_alias="CM_AUI.2",
        title="date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_aui_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_aui_3",
            "source",
            "CM_AUI.3",
        ),
        serialization_alias="CM_AUI.3",
        title="source",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
