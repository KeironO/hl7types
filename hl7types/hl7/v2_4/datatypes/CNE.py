"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: CNE
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CNE(HL7Composite):
    """Coded with no exceptions (S2.9.8).

    Attributes
    ----------
    cne_1 : str | None
        CNE.1 (opt) - identifier (ST) (ST)

    cne_2 : str | None
        CNE.2 (opt) - text (ST)

    cne_3 : str | None
        CNE.3 (opt) - name of coding system (IS)

    cne_4 : str | None
        CNE.4 (opt) - alternate identifier (ST) (ST)

    cne_5 : str | None
        CNE.5 (opt) - alternate text (ST)

    cne_6 : str | None
        CNE.6 (opt) - name of alternate coding system (IS)

    cne_7 : str | None
        CNE.7 (opt) - coding system version ID (ST)

    cne_8 : str | None
        CNE.8 (opt) - alternate coding system version ID (ST)

    cne_9 : str | None
        CNE.9 (opt) - original text (ST)
    """

    datatype_id = 'CNE'
    version = '2.4'

    cne_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_1",
            "identifier_st",
            "CNE.1",
        ),
        serialization_alias="CNE.1",
        title="identifier (ST)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_2",
            "text",
            "CNE.2",
        ),
        serialization_alias="CNE.2",
        title="text",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_3",
            "name_of_coding_system",
            "CNE.3",
        ),
        serialization_alias="CNE.3",
        title="name of coding system",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_4",
            "alternate_identifier_st",
            "CNE.4",
        ),
        serialization_alias="CNE.4",
        title="alternate identifier (ST)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_5",
            "alternate_text",
            "CNE.5",
        ),
        serialization_alias="CNE.5",
        title="alternate text",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_6",
            "name_of_alternate_coding_system",
            "CNE.6",
        ),
        serialization_alias="CNE.6",
        title="name of alternate coding system",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_7",
            "coding_system_version_id",
            "CNE.7",
        ),
        serialization_alias="CNE.7",
        title="coding system version ID",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_8",
            "alternate_coding_system_version_id",
            "CNE.8",
        ),
        serialization_alias="CNE.8",
        title="alternate coding system version ID",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_9",
            "original_text",
            "CNE.9",
        ),
        serialization_alias="CNE.9",
        title="original text",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
