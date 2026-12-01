"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: SCV
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CWE import CWE


class SCV(HL7Composite):
    """Scheduling class value pair (S2.A.68).

    Attributes
    ----------
    scv_1 : CWE | None
        SCV.1 (opt) - Parameter Class (CWE)

    scv_2 : str | None
        SCV.2 (opt) - Parameter Value (ST)
    """

    datatype_id = 'SCV'
    version = '2.6'

    scv_1: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "scv_1",
            "parameter_class",
            "SCV.1",
        ),
        serialization_alias="SCV.1",
        title="Parameter Class",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    scv_2: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "scv_2",
            "parameter_value",
            "SCV.2",
        ),
        serialization_alias="SCV.2",
        title="Parameter Value",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
