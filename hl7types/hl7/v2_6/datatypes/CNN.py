"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: CNN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CNN(HL7Composite):
    """Composite id number and name simplified (S2.A.9).

    Attributes
    ----------
    cnn_1 : str | None
        CNN.1 (opt) - ID Number (ST)

    cnn_2 : str | None
        CNN.2 (opt) - Family Name (ST)

    cnn_3 : str | None
        CNN.3 (opt) - Given Name (ST)

    cnn_4 : str | None
        CNN.4 (opt) - Second and Further Given Names or Initials Thereof (ST)

    cnn_5 : str | None
        CNN.5 (opt) - Suffix (e.g., JR or III) (ST)

    cnn_6 : str | None
        CNN.6 (opt) - Prefix (e.g., DR) (ST)

    cnn_7 : str | None
        CNN.7 (opt) - Degree (e.g., MD (IS)

    cnn_8 : str | None
        CNN.8 (opt) - Source Table (IS)

    cnn_9 : str | None
        CNN.9 (opt) - Assigning Authority   - Namespace ID (IS)

    cnn_10 : str | None
        CNN.10 (opt) - Assigning Authority  - Universal ID (ST)

    cnn_11 : str | None
        CNN.11 (opt) - Assigning Authority  - Universal ID Type (ID)
    """

    datatype_id = 'CNN'
    version = '2.6'

    cnn_1: Optional[str] = Field(
        default=None,
        max_length=15,
        validation_alias=AliasChoices(
            "cnn_1",
            "id_number",
            "CNN.1",
        ),
        serialization_alias="CNN.1",
        title="ID Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_2: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "cnn_2",
            "family_name",
            "CNN.2",
        ),
        serialization_alias="CNN.2",
        title="Family Name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_3: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "cnn_3",
            "given_name",
            "CNN.3",
        ),
        serialization_alias="CNN.3",
        title="Given Name",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_4: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "cnn_4",
            "second_and_further_given_names_or_initials_thereof",
            "CNN.4",
        ),
        serialization_alias="CNN.4",
        title="Second and Further Given Names or Initials Thereof",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_5: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "cnn_5",
            "suffix_e_g_jr_or_iii",
            "CNN.5",
        ),
        serialization_alias="CNN.5",
        title="Suffix (e.g., JR or III)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_6: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "cnn_6",
            "prefix_e_g_dr",
            "CNN.6",
        ),
        serialization_alias="CNN.6",
        title="Prefix (e.g., DR)",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_7: Optional[str] = Field(
        default=None,
        max_length=5,
        validation_alias=AliasChoices(
            "cnn_7",
            "degree_e_g_md",
            "CNN.7",
        ),
        serialization_alias="CNN.7",
        title="Degree (e.g., MD",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_8: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "cnn_8",
            "source_table",
            "CNN.8",
        ),
        serialization_alias="CNN.8",
        title="Source Table",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_9: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "cnn_9",
            "assigning_authority_namespace_id",
            "CNN.9",
        ),
        serialization_alias="CNN.9",
        title="Assigning Authority   - Namespace ID",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_10: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "cnn_10",
            "assigning_authority_universal_id",
            "CNN.10",
        ),
        serialization_alias="CNN.10",
        title="Assigning Authority  - Universal ID",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cnn_11: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "cnn_11",
            "assigning_authority_universal_id_type",
            "CNN.11",
        ),
        serialization_alias="CNN.11",
        title="Assigning Authority  - Universal ID Type",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
