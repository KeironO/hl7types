"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: QIP
Type: Datatype
"""
from __future__ import annotations

from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class QIP(HL7Composite):
    """Query input parameter list (S2.A.59).

    Attributes
    ----------
    qip_1 : str
        QIP.1 (req) - Segment Field Name (ST)

    qip_2 : str
        QIP.2 (req) - Values (ST)
    """

    datatype_id = 'QIP'
    version = '2.6'

    qip_1: str = Field(
        max_length=12,
        validation_alias=AliasChoices(
            "qip_1",
            "segment_field_name",
            "QIP.1",
        ),
        serialization_alias="QIP.1",
        title="Segment Field Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    qip_2: str = Field(
        max_length=199,
        validation_alias=AliasChoices(
            "qip_2",
            "values",
            "QIP.2",
        ),
        serialization_alias="QIP.2",
        title="Values",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
