"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_LA1
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .HD import HD


class CM_LA1(HL7Composite):
    """Location with address information.

    Attributes
    ----------
    cm_la1_1 : str | None
        CM_LA1.1 (opt) - point of care (ST) (ST)

    cm_la1_2 : str | None
        CM_LA1.2 (opt) - room (IS)

    cm_la1_3 : str | None
        CM_LA1.3 (opt) - bed (IS)

    cm_la1_4 : HD | None
        CM_LA1.4 (opt) - facility (HD) (HD)

    cm_la1_5 : str | None
        CM_LA1.5 (opt) - location status (IS)

    cm_la1_6 : str | None
        CM_LA1.6 (opt) - person location type (IS)

    cm_la1_7 : str | None
        CM_LA1.7 (opt) - building (IS)

    cm_la1_8 : str | None
        CM_LA1.8 (opt) - floor (ST)

    cm_la1_9 : str | None
        CM_LA1.9 (opt) - street address (ST)

    cm_la1_10 : str | None
        CM_LA1.10 (opt) - other designation (ST)

    cm_la1_11 : str | None
        CM_LA1.11 (opt) - city (ST)

    cm_la1_12 : str | None
        CM_LA1.12 (opt) - state or province (ST)

    cm_la1_13 : str | None
        CM_LA1.13 (opt) - zip or postal code (ST)

    cm_la1_14 : str | None
        CM_LA1.14 (opt) - country (ID)

    cm_la1_15 : str | None
        CM_LA1.15 (opt) - address type (ID)

    cm_la1_16 : str | None
        CM_LA1.16 (opt) - other geographic designation (ST)
    """

    datatype_id = 'CM_LA1'
    version = '2.3'

    cm_la1_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_1",
            "point_of_care_st",
            "CM_LA1.1",
        ),
        serialization_alias="CM_LA1.1",
        title="point of care (ST)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_2",
            "room",
            "CM_LA1.2",
        ),
        serialization_alias="CM_LA1.2",
        title="room",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_3",
            "bed",
            "CM_LA1.3",
        ),
        serialization_alias="CM_LA1.3",
        title="bed",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_4: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_4",
            "facility_hd",
            "CM_LA1.4",
        ),
        serialization_alias="CM_LA1.4",
        title="facility (HD)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_5",
            "location_status",
            "CM_LA1.5",
        ),
        serialization_alias="CM_LA1.5",
        title="location status",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_6",
            "person_location_type",
            "CM_LA1.6",
        ),
        serialization_alias="CM_LA1.6",
        title="person location type",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_7",
            "building",
            "CM_LA1.7",
        ),
        serialization_alias="CM_LA1.7",
        title="building",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_8",
            "floor",
            "CM_LA1.8",
        ),
        serialization_alias="CM_LA1.8",
        title="floor",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_9",
            "street_address",
            "CM_LA1.9",
        ),
        serialization_alias="CM_LA1.9",
        title="street address",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_10",
            "other_designation",
            "CM_LA1.10",
        ),
        serialization_alias="CM_LA1.10",
        title="other designation",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_11",
            "city",
            "CM_LA1.11",
        ),
        serialization_alias="CM_LA1.11",
        title="city",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_12",
            "state_or_province",
            "CM_LA1.12",
        ),
        serialization_alias="CM_LA1.12",
        title="state or province",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_13",
            "zip_or_postal_code",
            "CM_LA1.13",
        ),
        serialization_alias="CM_LA1.13",
        title="zip or postal code",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_14: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_14",
            "country",
            "CM_LA1.14",
        ),
        serialization_alias="CM_LA1.14",
        title="country",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_15: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_15",
            "address_type",
            "CM_LA1.15",
        ),
        serialization_alias="CM_LA1.15",
        title="address type",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_la1_16: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_la1_16",
            "other_geographic_designation",
            "CM_LA1.16",
        ),
        serialization_alias="CM_LA1.16",
        title="other geographic designation",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
