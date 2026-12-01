"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_PLACER
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_PLACER(HL7Composite):
    """Auftragsnummer des auftraggebers / der auftraggebenden stelle.

    Attributes
    ----------
    cm_placer_1 : str | None
        CM_PLACER.1 (opt) - unique placer id (ID)

    cm_placer_2 : str | None
        CM_PLACER.2 (opt) - placer application (ID)
    """

    datatype_id = 'CM_PLACER'
    version = '2.2'

    cm_placer_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_placer_1",
            "unique_placer_id",
            "CM_PLACER.1",
        ),
        serialization_alias="CM_PLACER.1",
        title="unique placer id",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_placer_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_placer_2",
            "placer_application",
            "CM_PLACER.2",
        ),
        serialization_alias="CM_PLACER.2",
        title="placer application",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
