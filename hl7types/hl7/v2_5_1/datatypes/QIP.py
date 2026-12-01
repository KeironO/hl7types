"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: QIP
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class QIP(HL7Composite):
    """Query input parameter list (S2.A.1.59).

    Attributes
    ----------
    qip_1 : str | None
        QIP.1 (opt) - Segment Field Name (ST)

    qip_2 : str | None
        QIP.2 (opt) - Values (ST)
    """

    datatype_id = 'QIP'
    version = '2.5.1'

    qip_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qip_1",
            "segment_field_name",
            "QIP.1",
        ),
        serialization_alias="QIP.1",
        title="Segment Field Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    qip_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qip_2",
            "values",
            "QIP.2",
        ),
        serialization_alias="QIP.2",
        title="Values",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
