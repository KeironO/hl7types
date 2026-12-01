"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CN_PHYSICIAN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .AD import AD


class CN_PHYSICIAN(HL7Composite):
    """Cn für ärzte.

    Attributes
    ----------
    cn_physician_1 : str | None
        CN_PHYSICIAN.1 (opt) - physician ID (ID)

    cn_physician_2 : str | None
        CN_PHYSICIAN.2 (opt) - familiy name (ST)

    cn_physician_3 : str | None
        CN_PHYSICIAN.3 (opt) - given name (ST)

    cn_physician_4 : str | None
        CN_PHYSICIAN.4 (opt) - middle initial or name (ST)

    cn_physician_5 : str | None
        CN_PHYSICIAN.5 (opt) - suffix (e.g. JR or III) (ST)

    cn_physician_6 : str | None
        CN_PHYSICIAN.6 (opt) - prefix (e.g. DR) (ST)

    cn_physician_7 : str | None
        CN_PHYSICIAN.7 (opt) - degree (e.g. MD) (ST)

    cn_physician_8 : str | None
        CN_PHYSICIAN.8 (opt) - source table id (ID)

    cn_physician_9 : AD | None
        CN_PHYSICIAN.9 (opt) - Adresse (AD)

    cn_physician_10 : str | None
        CN_PHYSICIAN.10 (opt) - Telefon (TN)

    cn_physician_11 : str | None
        CN_PHYSICIAN.11 (opt) - Faxnummer (TN)

    cn_physician_12 : str | None
        CN_PHYSICIAN.12 (opt) - Online-Nummer (TN)

    cn_physician_13 : str | None
        CN_PHYSICIAN.13 (opt) - E-Mail (ST)
    """

    datatype_id = 'CN_PHYSICIAN'
    version = '2.2'

    cn_physician_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_1",
            "physician_id",
            "CN_PHYSICIAN.1",
        ),
        serialization_alias="CN_PHYSICIAN.1",
        title="physician ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_2",
            "familiy_name",
            "CN_PHYSICIAN.2",
        ),
        serialization_alias="CN_PHYSICIAN.2",
        title="familiy name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_3",
            "given_name",
            "CN_PHYSICIAN.3",
        ),
        serialization_alias="CN_PHYSICIAN.3",
        title="given name",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_4",
            "middle_initial_or_name",
            "CN_PHYSICIAN.4",
        ),
        serialization_alias="CN_PHYSICIAN.4",
        title="middle initial or name",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_5",
            "suffix_e_g_jr_or_iii",
            "CN_PHYSICIAN.5",
        ),
        serialization_alias="CN_PHYSICIAN.5",
        title="suffix (e.g. JR or III)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_6",
            "prefix_e_g_dr",
            "CN_PHYSICIAN.6",
        ),
        serialization_alias="CN_PHYSICIAN.6",
        title="prefix (e.g. DR)",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_7",
            "degree_e_g_md",
            "CN_PHYSICIAN.7",
        ),
        serialization_alias="CN_PHYSICIAN.7",
        title="degree (e.g. MD)",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_8",
            "source_table_id",
            "CN_PHYSICIAN.8",
        ),
        serialization_alias="CN_PHYSICIAN.8",
        title="source table id",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_9: Optional[AD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_9",
            "adresse",
            "CN_PHYSICIAN.9",
        ),
        serialization_alias="CN_PHYSICIAN.9",
        title="Adresse",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'AD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_10",
            "telefon",
            "CN_PHYSICIAN.10",
        ),
        serialization_alias="CN_PHYSICIAN.10",
        title="Telefon",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'TN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_11",
            "faxnummer",
            "CN_PHYSICIAN.11",
        ),
        serialization_alias="CN_PHYSICIAN.11",
        title="Faxnummer",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'TN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_12",
            "online_nummer",
            "CN_PHYSICIAN.12",
        ),
        serialization_alias="CN_PHYSICIAN.12",
        title="Online-Nummer",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'TN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cn_physician_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cn_physician_13",
            "e_mail",
            "CN_PHYSICIAN.13",
        ),
        serialization_alias="CN_PHYSICIAN.13",
        title="E-Mail",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
