"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: CN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .FN import FN
from .HD import HD


class CN(HL7Composite):
    """Composite id number and name (S2.9.7).

    Attributes
    ----------
    cn_1 : str | None
        CN.1 (opt) - ID number (ST) (ST)

    cn_2 : FN | None
        CN.2 (opt) - family name (FN)

    cn_3 : str | None
        CN.3 (opt) - given name (ST)

    cn_4 : str | None
        CN.4 (opt) - second and further given names or initials thereof (ST)

    cn_5 : str | None
        CN.5 (opt) - suffix (e.g., JR or III) (ST)

    cn_6 : str | None
        CN.6 (opt) - prefix (e.g., DR) (ST)

    cn_7 : str | None
        CN.7 (opt) - degree (e.g., MD) (IS)

    cn_8 : str | None
        CN.8 (opt) - source table (IS)

    cn_9 : HD | None
        CN.9 (opt) - assigning authority (HD)
    """

    datatype_id = 'CN'
    version = '2.4'

    cn_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_1",
            "id_number_st",
            "CN.1",
        ),
        serialization_alias="CN.1",
        title="ID number (ST)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_2: Optional[FN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_2",
            "family_name",
            "CN.2",
        ),
        serialization_alias="CN.2",
        title="family name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'FN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_3",
            "given_name",
            "CN.3",
        ),
        serialization_alias="CN.3",
        title="given name",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_4",
            "second_and_further_given_names_or_initials_thereof",
            "CN.4",
        ),
        serialization_alias="CN.4",
        title="second and further given names or initials thereof",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_5",
            "suffix_e_g_jr_or_iii",
            "CN.5",
        ),
        serialization_alias="CN.5",
        title="suffix (e.g., JR or III)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_6",
            "prefix_e_g_dr",
            "CN.6",
        ),
        serialization_alias="CN.6",
        title="prefix (e.g., DR)",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_7",
            "degree_e_g_md",
            "CN.7",
        ),
        serialization_alias="CN.7",
        title="degree (e.g., MD)",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_8",
            "source_table",
            "CN.8",
        ),
        serialization_alias="CN.8",
        title="source table",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_9: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_9",
            "assigning_authority",
            "CN.9",
        ),
        serialization_alias="CN.9",
        title="assigning authority",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
