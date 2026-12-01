"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_FILLER
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_FILLER(HL7Composite):
    """Bearbeitungsnummer der leistungsstelle.

    Attributes
    ----------
    cm_filler_1 : str | None
        CM_FILLER.1 (opt) - unique filler id (ID)

    cm_filler_2 : str | None
        CM_FILLER.2 (opt) - filler application ID (ID)
    """

    datatype_id = 'CM_FILLER'
    version = '2.2'

    cm_filler_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_filler_1",
            "unique_filler_id",
            "CM_FILLER.1",
        ),
        serialization_alias="CM_FILLER.1",
        title="unique filler id",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_filler_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_filler_2",
            "filler_application_id",
            "CM_FILLER.2",
        ),
        serialization_alias="CM_FILLER.2",
        title="filler application ID",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
