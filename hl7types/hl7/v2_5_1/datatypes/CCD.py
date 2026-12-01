"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: CCD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class CCD(HL7Composite):
    """Charge code and date (S2.A.1.3).

    Attributes
    ----------
    ccd_1 : str | None
        CCD.1 (opt) - Invocation Event (ID)

    ccd_2 : TS | None
        CCD.2 (opt) - Date/time (TS)
    """

    datatype_id = 'CCD'
    version = '2.5.1'

    ccd_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ccd_1",
            "invocation_event",
            "CCD.1",
        ),
        serialization_alias="CCD.1",
        title="Invocation Event",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ccd_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ccd_2",
            "date_time",
            "CCD.2",
        ),
        serialization_alias="CCD.2",
        title="Date/time",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
