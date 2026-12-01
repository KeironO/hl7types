"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_DLD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class CM_DLD(HL7Composite):
    """Discharge location.

    Attributes
    ----------
    cm_dld_1 : str | None
        CM_DLD.1 (opt) - discharge location (ID)

    cm_dld_2 : TS | None
        CM_DLD.2 (opt) - effective date (TS)
    """

    datatype_id = 'CM_DLD'
    version = '2.3'

    cm_dld_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_dld_1",
            "discharge_location",
            "CM_DLD.1",
        ),
        serialization_alias="CM_DLD.1",
        title="discharge location",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_dld_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_dld_2",
            "effective_date",
            "CM_DLD.2",
        ),
        serialization_alias="CM_DLD.2",
        title="effective date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
