"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_JOB_CODE
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_JOB_CODE(HL7Composite):
    """Berufsbezeichnung.

    Attributes
    ----------
    cm_job_code_1 : str | None
        CM_JOB_CODE.1 (opt) - job code (ID)

    cm_job_code_2 : str | None
        CM_JOB_CODE.2 (opt) - employee classification (ID)
    """

    datatype_id = 'CM_JOB_CODE'
    version = '2.2'

    cm_job_code_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_job_code_1",
            "job_code",
            "CM_JOB_CODE.1",
        ),
        serialization_alias="CM_JOB_CODE.1",
        title="job code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_job_code_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_job_code_2",
            "employee_classification",
            "CM_JOB_CODE.2",
        ),
        serialization_alias="CM_JOB_CODE.2",
        title="employee classification",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
