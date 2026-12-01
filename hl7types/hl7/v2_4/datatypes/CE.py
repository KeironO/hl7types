"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: CE
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CE(HL7Composite):
    """Coded element (S2.9.3).

    Attributes
    ----------
    ce_1 : str | None
        CE.1 (opt) - identifier (ST) (ST)

    ce_2 : str | None
        CE.2 (opt) - text (ST)

    ce_3 : str | None
        CE.3 (opt) - name of coding system (IS)

    ce_4 : str | None
        CE.4 (opt) - alternate identifier (ST) (ST)

    ce_5 : str | None
        CE.5 (opt) - alternate text (ST)

    ce_6 : str | None
        CE.6 (opt) - name of alternate coding system (IS)
    """

    datatype_id = 'CE'
    version = '2.4'

    ce_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ce_1",
            "identifier_st",
            "CE.1",
        ),
        serialization_alias="CE.1",
        title="identifier (ST)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ce_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ce_2",
            "text",
            "CE.2",
        ),
        serialization_alias="CE.2",
        title="text",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ce_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ce_3",
            "name_of_coding_system",
            "CE.3",
        ),
        serialization_alias="CE.3",
        title="name of coding system",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ce_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ce_4",
            "alternate_identifier_st",
            "CE.4",
        ),
        serialization_alias="CE.4",
        title="alternate identifier (ST)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ce_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ce_5",
            "alternate_text",
            "CE.5",
        ),
        serialization_alias="CE.5",
        title="alternate text",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ce_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ce_6",
            "name_of_alternate_coding_system",
            "CE.6",
        ),
        serialization_alias="CE.6",
        title="name of alternate coding system",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
