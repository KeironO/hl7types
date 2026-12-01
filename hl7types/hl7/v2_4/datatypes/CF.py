"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: CF
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CF(HL7Composite):
    """Coded element with formatted values (S2.9.4).

    Attributes
    ----------
    cf_1 : str | None
        CF.1 (opt) - identifier (ID) (ID)

    cf_2 : str | None
        CF.2 (opt) - formatted text (FT)

    cf_3 : str | None
        CF.3 (opt) - name of coding system (IS)

    cf_4 : str | None
        CF.4 (opt) - alternate identifier (ID) (ID)

    cf_5 : str | None
        CF.5 (opt) - alternate formatted text (FT)

    cf_6 : str | None
        CF.6 (opt) - name of alternate coding system (IS)
    """

    datatype_id = 'CF'
    version = '2.4'

    cf_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cf_1",
            "identifier_id",
            "CF.1",
        ),
        serialization_alias="CF.1",
        title="identifier (ID)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cf_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cf_2",
            "formatted_text",
            "CF.2",
        ),
        serialization_alias="CF.2",
        title="formatted text",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cf_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cf_3",
            "name_of_coding_system",
            "CF.3",
        ),
        serialization_alias="CF.3",
        title="name of coding system",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cf_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cf_4",
            "alternate_identifier_id",
            "CF.4",
        ),
        serialization_alias="CF.4",
        title="alternate identifier (ID)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cf_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cf_5",
            "alternate_formatted_text",
            "CF.5",
        ),
        serialization_alias="CF.5",
        title="alternate formatted text",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cf_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cf_6",
            "name_of_alternate_coding_system",
            "CF.6",
        ),
        serialization_alias="CF.6",
        title="name of alternate coding system",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
