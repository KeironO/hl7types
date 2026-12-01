"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: QIP
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class QIP(HL7Composite):
    """Query input parameter list (S2.8.32).

    Attributes
    ----------
    qip_1 : str | None
        QIP.1 (opt) - field name (ST)

    qip_2 : str | None
        QIP.2 (opt) - value1&value2&value3 (ST)
    """

    datatype_id = 'QIP'
    version = '2.3.1'

    qip_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qip_1",
            "field_name",
            "QIP.1",
        ),
        serialization_alias="QIP.1",
        title="field name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    qip_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qip_2",
            "value1_value2_value3",
            "QIP.2",
        ),
        serialization_alias="QIP.2",
        title="value1&value2&value3",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
