"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: CWE
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CWE(HL7Composite):
    """Coded with exceptions (S2.9.11).

    Attributes
    ----------
    cwe_1 : str | None
        CWE.1 (opt) - identifier (ST) (ST)

    cwe_2 : str | None
        CWE.2 (opt) - text (ST)

    cwe_3 : str | None
        CWE.3 (opt) - name of coding system (IS)

    cwe_4 : str | None
        CWE.4 (opt) - alternate identifier (ST) (ST)

    cwe_5 : str | None
        CWE.5 (opt) - alternate text (ST)

    cwe_6 : str | None
        CWE.6 (opt) - name of alternate coding system (IS)

    cwe_7 : str | None
        CWE.7 (opt) - coding system version ID (ST)

    cwe_8 : str | None
        CWE.8 (opt) - alternate coding system version ID (ST)

    cwe_9 : str | None
        CWE.9 (opt) - original text (ST)
    """

    datatype_id = 'CWE'
    version = '2.4'

    cwe_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_1",
            "identifier_st",
            "CWE.1",
        ),
        serialization_alias="CWE.1",
        title="identifier (ST)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cwe_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_2",
            "text",
            "CWE.2",
        ),
        serialization_alias="CWE.2",
        title="text",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cwe_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_3",
            "name_of_coding_system",
            "CWE.3",
        ),
        serialization_alias="CWE.3",
        title="name of coding system",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cwe_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_4",
            "alternate_identifier_st",
            "CWE.4",
        ),
        serialization_alias="CWE.4",
        title="alternate identifier (ST)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cwe_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_5",
            "alternate_text",
            "CWE.5",
        ),
        serialization_alias="CWE.5",
        title="alternate text",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cwe_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_6",
            "name_of_alternate_coding_system",
            "CWE.6",
        ),
        serialization_alias="CWE.6",
        title="name of alternate coding system",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cwe_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_7",
            "coding_system_version_id",
            "CWE.7",
        ),
        serialization_alias="CWE.7",
        title="coding system version ID",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cwe_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_8",
            "alternate_coding_system_version_id",
            "CWE.8",
        ),
        serialization_alias="CWE.8",
        title="alternate coding system version ID",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cwe_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cwe_9",
            "original_text",
            "CWE.9",
        ),
        serialization_alias="CWE.9",
        title="original text",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
