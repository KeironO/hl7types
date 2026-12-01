"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_RI
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_RI(HL7Composite):
    """Interval (S4.4).

    Attributes
    ----------
    cm_ri_1 : str | None
        CM_RI.1 (opt) - repeat pattern (IS)

    cm_ri_2 : str | None
        CM_RI.2 (opt) - explicit time interval (ST)
    """

    datatype_id = 'CM_RI'
    version = '2.3'

    cm_ri_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_ri_1",
            "repeat_pattern",
            "CM_RI.1",
        ),
        serialization_alias="CM_RI.1",
        title="repeat pattern",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_ri_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_ri_2",
            "explicit_time_interval",
            "CM_RI.2",
        ),
        serialization_alias="CM_RI.2",
        title="explicit time interval",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
