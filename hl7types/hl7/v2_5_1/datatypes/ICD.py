"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ICD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class ICD(HL7Composite):
    """Insurance certification definition (S2.A.1.34).

    Attributes
    ----------
    icd_1 : str | None
        ICD.1 (opt) - Certification Patient Type (IS)

    icd_2 : str | None
        ICD.2 (opt) - Certification Required (ID)

    icd_3 : TS | None
        ICD.3 (opt) - Date/Time Certification Required (TS)
    """

    datatype_id = 'ICD'
    version = '2.5.1'

    icd_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "icd_1",
            "certification_patient_type",
            "ICD.1",
        ),
        serialization_alias="ICD.1",
        title="Certification Patient Type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    icd_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "icd_2",
            "certification_required",
            "ICD.2",
        ),
        serialization_alias="ICD.2",
        title="Certification Required",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    icd_3: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "icd_3",
            "date_time_certification_required",
            "ICD.3",
        ),
        serialization_alias="ICD.3",
        title="Date/Time Certification Required",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
