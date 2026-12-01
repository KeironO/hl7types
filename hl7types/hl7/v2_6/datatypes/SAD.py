"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: SAD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class SAD(HL7Composite):
    """Street address (S2.A.67).

    Attributes
    ----------
    sad_1 : str | None
        SAD.1 (opt) - Street or Mailing Address (ST)

    sad_2 : str | None
        SAD.2 (opt) - Street Name (ST)

    sad_3 : str | None
        SAD.3 (opt) - Dwelling Number (ST)
    """

    datatype_id = 'SAD'
    version = '2.6'

    sad_1: Optional[str] = Field(
        default=None,
        max_length=120,
        validation_alias=AliasChoices(
            "sad_1",
            "street_or_mailing_address",
            "SAD.1",
        ),
        serialization_alias="SAD.1",
        title="Street or Mailing Address",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sad_2: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "sad_2",
            "street_name",
            "SAD.2",
        ),
        serialization_alias="SAD.2",
        title="Street Name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sad_3: Optional[str] = Field(
        default=None,
        max_length=12,
        validation_alias=AliasChoices(
            "sad_3",
            "dwelling_number",
            "SAD.3",
        ),
        serialization_alias="SAD.3",
        title="Dwelling Number",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
