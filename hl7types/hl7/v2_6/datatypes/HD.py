"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: HD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class HD(HL7Composite):
    """Hierarchic designator (S2.A.33).

    Attributes
    ----------
    hd_1 : str | None
        HD.1 (opt) - Namespace ID (IS)

    hd_2 : str | None
        HD.2 (opt) - Universal ID (ST)

    hd_3 : str | None
        HD.3 (opt) - Universal ID Type (ID)
    """

    datatype_id = 'HD'
    version = '2.6'

    hd_1: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "hd_1",
            "namespace_id",
            "HD.1",
        ),
        serialization_alias="HD.1",
        title="Namespace ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    hd_2: Optional[str] = Field(
        default=None,
        max_length=999,
        validation_alias=AliasChoices(
            "hd_2",
            "universal_id",
            "HD.2",
        ),
        serialization_alias="HD.2",
        title="Universal ID",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    hd_3: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "hd_3",
            "universal_id_type",
            "HD.3",
        ),
        serialization_alias="HD.3",
        title="Universal ID Type",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
