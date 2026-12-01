"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: LA2
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .HD import HD


class LA2(HL7Composite):
    """Location with address information (variant 2).

    Attributes
    ----------
    la2_1 : str | None
        LA2.1 (opt) - point of care (IS) (IS)

    la2_2 : str | None
        LA2.2 (opt) - room (IS)

    la2_3 : str | None
        LA2.3 (opt) - bed (IS)

    la2_4 : HD | None
        LA2.4 (opt) - facility (HD) (HD)

    la2_5 : str | None
        LA2.5 (opt) - location status (IS)

    la2_6 : str | None
        LA2.6 (opt) - person location type (IS)

    la2_7 : str | None
        LA2.7 (opt) - building (IS)

    la2_8 : str | None
        LA2.8 (opt) - floor (IS)

    la2_9 : str | None
        LA2.9 (opt) - street address (ST) (ST)

    la2_10 : str | None
        LA2.10 (opt) - other designation (ST)

    la2_11 : str | None
        LA2.11 (opt) - city (ST)

    la2_12 : str | None
        LA2.12 (opt) - state or province (ST)

    la2_13 : str | None
        LA2.13 (opt) - zip or postal code (ST)

    la2_14 : str | None
        LA2.14 (opt) - country (ID)

    la2_15 : str | None
        LA2.15 (opt) - address type (ID)

    la2_16 : str | None
        LA2.16 (opt) - other geographic designation (ST)
    """

    datatype_id = 'LA2'
    version = '2.4'

    la2_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_1",
            "point_of_care_is",
            "LA2.1",
        ),
        serialization_alias="LA2.1",
        title="point of care (IS)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_2",
            "room",
            "LA2.2",
        ),
        serialization_alias="LA2.2",
        title="room",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_3",
            "bed",
            "LA2.3",
        ),
        serialization_alias="LA2.3",
        title="bed",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_4: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_4",
            "facility_hd",
            "LA2.4",
        ),
        serialization_alias="LA2.4",
        title="facility (HD)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_5",
            "location_status",
            "LA2.5",
        ),
        serialization_alias="LA2.5",
        title="location status",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_6",
            "person_location_type",
            "LA2.6",
        ),
        serialization_alias="LA2.6",
        title="person location type",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_7",
            "building",
            "LA2.7",
        ),
        serialization_alias="LA2.7",
        title="building",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_8",
            "floor",
            "LA2.8",
        ),
        serialization_alias="LA2.8",
        title="floor",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_9",
            "street_address_st",
            "LA2.9",
        ),
        serialization_alias="LA2.9",
        title="street address (ST)",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_10",
            "other_designation",
            "LA2.10",
        ),
        serialization_alias="LA2.10",
        title="other designation",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_11",
            "city",
            "LA2.11",
        ),
        serialization_alias="LA2.11",
        title="city",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_12",
            "state_or_province",
            "LA2.12",
        ),
        serialization_alias="LA2.12",
        title="state or province",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_13",
            "zip_or_postal_code",
            "LA2.13",
        ),
        serialization_alias="LA2.13",
        title="zip or postal code",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_14: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_14",
            "country",
            "LA2.14",
        ),
        serialization_alias="LA2.14",
        title="country",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_15: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_15",
            "address_type",
            "LA2.15",
        ),
        serialization_alias="LA2.15",
        title="address type",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la2_16: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la2_16",
            "other_geographic_designation",
            "LA2.16",
        ),
        serialization_alias="LA2.16",
        title="other geographic designation",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
