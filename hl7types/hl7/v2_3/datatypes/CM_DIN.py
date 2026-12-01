"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_DIN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE
from .TS import TS


class CM_DIN(HL7Composite):
    """Activation date.

    Attributes
    ----------
    cm_din_1 : TS | None
        CM_DIN.1 (opt) - date (TS)

    cm_din_2 : CE | None
        CM_DIN.2 (opt) - institution name (CE)
    """

    datatype_id = 'CM_DIN'
    version = '2.3'

    cm_din_1: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_din_1",
            "date",
            "CM_DIN.1",
        ),
        serialization_alias="CM_DIN.1",
        title="date",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_din_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_din_2",
            "institution_name",
            "CM_DIN.2",
        ),
        serialization_alias="CM_DIN.2",
        title="institution name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
