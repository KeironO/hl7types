"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: XTN
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class XTN(HL7Composite):
    """Extended telecommunication number (S2.A.1.89).

    Attributes
    ----------
    xtn_1 : str | None
        XTN.1 (opt) - Telephone Number (ST)

    xtn_2 : str | None
        XTN.2 (opt) - Telecommunication Use Code (ID)

    xtn_3 : str | None
        XTN.3 (opt) - Telecommunication Equipment Type (ID)

    xtn_4 : str | None
        XTN.4 (opt) - Email Address (ST)

    xtn_5 : str | None
        XTN.5 (opt) - Country Code (NM)

    xtn_6 : str | None
        XTN.6 (opt) - Area/City Code (NM)

    xtn_7 : str | None
        XTN.7 (opt) - Local Number (NM)

    xtn_8 : str | None
        XTN.8 (opt) - Extension (NM)

    xtn_9 : str | None
        XTN.9 (opt) - Any Text (ST)

    xtn_10 : str | None
        XTN.10 (opt) - Extension Prefix (ST)

    xtn_11 : str | None
        XTN.11 (opt) - Speed Dial Code (ST)

    xtn_12 : str | None
        XTN.12 (opt) - Unformatted Telephone number (ST)
    """

    datatype_id = 'XTN'
    version = '2.5.1'

    xtn_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_1",
            "telephone_number",
            "XTN.1",
        ),
        serialization_alias="XTN.1",
        title="Telephone Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_2",
            "telecommunication_use_code",
            "XTN.2",
        ),
        serialization_alias="XTN.2",
        title="Telecommunication Use Code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_3",
            "telecommunication_equipment_type",
            "XTN.3",
        ),
        serialization_alias="XTN.3",
        title="Telecommunication Equipment Type",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_4",
            "email_address",
            "XTN.4",
        ),
        serialization_alias="XTN.4",
        title="Email Address",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_5",
            "country_code",
            "XTN.5",
        ),
        serialization_alias="XTN.5",
        title="Country Code",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_6",
            "area_city_code",
            "XTN.6",
        ),
        serialization_alias="XTN.6",
        title="Area/City Code",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_7",
            "local_number",
            "XTN.7",
        ),
        serialization_alias="XTN.7",
        title="Local Number",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_8",
            "extension",
            "XTN.8",
        ),
        serialization_alias="XTN.8",
        title="Extension",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_9",
            "any_text",
            "XTN.9",
        ),
        serialization_alias="XTN.9",
        title="Any Text",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_10",
            "extension_prefix",
            "XTN.10",
        ),
        serialization_alias="XTN.10",
        title="Extension Prefix",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_11",
            "speed_dial_code",
            "XTN.11",
        ),
        serialization_alias="XTN.11",
        title="Speed Dial Code",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xtn_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xtn_12",
            "unformatted_telephone_number",
            "XTN.12",
        ),
        serialization_alias="XTN.12",
        title="Unformatted Telephone number",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("xtn_5", "xtn_6", "xtn_7", "xtn_8", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
