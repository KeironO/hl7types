"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_PRACTITIONER
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_PRACTITIONER(HL7Composite):
    """Maßnahme durchgeführt von.

    Attributes
    ----------
    cm_practitioner_1 : str | None
        CM_PRACTITIONER.1 (opt) - Procedure Practitioner  ID (CN)

    cm_practitioner_2 : str | None
        CM_PRACTITIONER.2 (opt) - procedure practitioner type (ID)
    """

    datatype_id = 'CM_PRACTITIONER'
    version = '2.2'

    cm_practitioner_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_practitioner_1",
            "procedure_practitioner_id",
            "CM_PRACTITIONER.1",
        ),
        serialization_alias="CM_PRACTITIONER.1",
        title="Procedure Practitioner  ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_practitioner_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_practitioner_2",
            "procedure_practitioner_type",
            "CM_PRACTITIONER.2",
        ),
        serialization_alias="CM_PRACTITIONER.2",
        title="procedure practitioner type",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
