"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: DIN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE
from .TS import TS


class DIN(HL7Composite):
    """Activation date.

    Attributes
    ----------
    din_1 : TS | None
        DIN.1 (opt) - date (TS)

    din_2 : CE | None
        DIN.2 (opt) - institution name (CE)
    """

    datatype_id = 'DIN'
    version = '2.3.1'

    din_1: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "din_1",
            "date",
            "DIN.1",
        ),
        serialization_alias="DIN.1",
        title="date",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    din_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "din_2",
            "institution_name",
            "DIN.2",
        ),
        serialization_alias="DIN.2",
        title="institution name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
