"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_POSITION
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_POSITION(HL7Composite):
    """Sitzplatz bzw. saal / tisch / stuhl.

    Attributes
    ----------
    cm_position_1 : str | None
        CM_POSITION.1 (opt) - Saal (ST)

    cm_position_2 : str | None
        CM_POSITION.2 (opt) - Tisch (ST)

    cm_position_3 : str | None
        CM_POSITION.3 (opt) - Stuhl (ST)
    """

    datatype_id = 'CM_POSITION'
    version = '2.2'

    cm_position_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_position_1",
            "saal",
            "CM_POSITION.1",
        ),
        serialization_alias="CM_POSITION.1",
        title="Saal",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_position_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_position_2",
            "tisch",
            "CM_POSITION.2",
        ),
        serialization_alias="CM_POSITION.2",
        title="Tisch",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_position_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_position_3",
            "stuhl",
            "CM_POSITION.3",
        ),
        serialization_alias="CM_POSITION.3",
        title="Stuhl",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
