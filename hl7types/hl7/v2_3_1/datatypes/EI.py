"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: EI
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class EI(HL7Composite):
    """Entity identifier (S2.8.17).

    Attributes
    ----------
    ei_1 : str | None
        EI.1 (opt) - entity identifier (ST)

    ei_2 : str | None
        EI.2 (opt) - namespace ID (IS)

    ei_3 : str | None
        EI.3 (opt) - universal ID (ST)

    ei_4 : str | None
        EI.4 (opt) - universal ID type (ID)
    """

    datatype_id = 'EI'
    version = '2.3.1'

    ei_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ei_1",
            "entity_identifier",
            "EI.1",
        ),
        serialization_alias="EI.1",
        title="entity identifier",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ei_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ei_2",
            "namespace_id",
            "EI.2",
        ),
        serialization_alias="EI.2",
        title="namespace ID",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ei_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ei_3",
            "universal_id",
            "EI.3",
        ),
        serialization_alias="EI.3",
        title="universal ID",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ei_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ei_4",
            "universal_id_type",
            "EI.4",
        ),
        serialization_alias="EI.4",
        title="universal ID type",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
