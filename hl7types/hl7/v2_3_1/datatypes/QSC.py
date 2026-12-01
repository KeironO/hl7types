"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: QSC
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class QSC(HL7Composite):
    """Query selection criteria (S2.8.33).

    Attributes
    ----------
    qsc_1 : str | None
        QSC.1 (opt) - segment field name (ST)

    qsc_2 : str | None
        QSC.2 (opt) - relational operator (ID)

    qsc_3 : str | None
        QSC.3 (opt) - Value (ST)

    qsc_4 : str | None
        QSC.4 (opt) - relational conjunction (ID)
    """

    datatype_id = 'QSC'
    version = '2.3.1'

    qsc_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qsc_1",
            "segment_field_name",
            "QSC.1",
        ),
        serialization_alias="QSC.1",
        title="segment field name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    qsc_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qsc_2",
            "relational_operator",
            "QSC.2",
        ),
        serialization_alias="QSC.2",
        title="relational operator",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    qsc_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qsc_3",
            "value",
            "QSC.3",
        ),
        serialization_alias="QSC.3",
        title="Value",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    qsc_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qsc_4",
            "relational_conjunction",
            "QSC.4",
        ),
        serialization_alias="QSC.4",
        title="relational conjunction",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
