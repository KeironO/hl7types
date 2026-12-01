"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_CCD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class CM_CCD(HL7Composite):
    """Charge time.

    Attributes
    ----------
    cm_ccd_1 : str | None
        CM_CCD.1 (opt) - when to charge code (ID)

    cm_ccd_2 : TS | None
        CM_CCD.2 (opt) - date/time (TS)
    """

    datatype_id = 'CM_CCD'
    version = '2.3'

    cm_ccd_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_ccd_1",
            "when_to_charge_code",
            "CM_CCD.1",
        ),
        serialization_alias="CM_CCD.1",
        title="when to charge code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_ccd_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_ccd_2",
            "date_time",
            "CM_CCD.2",
        ),
        serialization_alias="CM_CCD.2",
        title="date/time",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
