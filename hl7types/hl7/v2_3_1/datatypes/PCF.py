"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PCF
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class PCF(HL7Composite):
    """Pre-certification required (S6.4.8.20).

    Attributes
    ----------
    pcf_1 : str | None
        PCF.1 (opt) - pre-certification patient type (IS)

    pcf_2 : str | None
        PCF.2 (opt) - pre-certification required (ID)

    pcf_3 : TS | None
        PCF.3 (opt) - pre-certification window (TS)
    """

    datatype_id = 'PCF'
    version = '2.3.1'

    pcf_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcf_1",
            "pre_certification_patient_type",
            "PCF.1",
        ),
        serialization_alias="PCF.1",
        title="pre-certification patient type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcf_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcf_2",
            "pre_certification_required",
            "PCF.2",
        ),
        serialization_alias="PCF.2",
        title="pre-certification required",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcf_3: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcf_3",
            "pre_certification_window",
            "PCF.3",
        ),
        serialization_alias="PCF.3",
        title="pre-certification window",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
