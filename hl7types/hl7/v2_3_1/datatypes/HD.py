"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: HD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class HD(HL7Composite):
    """Hierarchic designator (S2.8.20).

    Attributes
    ----------
    hd_1 : str | None
        HD.1 (opt) - namespace ID (IS)

    hd_2 : str | None
        HD.2 (opt) - universal ID (ST)

    hd_3 : str | None
        HD.3 (opt) - universal ID type (ID)
    """

    datatype_id = 'HD'
    version = '2.3.1'

    hd_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "hd_1",
            "namespace_id",
            "HD.1",
        ),
        serialization_alias="HD.1",
        title="namespace ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    hd_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "hd_2",
            "universal_id",
            "HD.2",
        ),
        serialization_alias="HD.2",
        title="universal ID",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    hd_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "hd_3",
            "universal_id_type",
            "HD.3",
        ),
        serialization_alias="HD.3",
        title="universal ID type",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
