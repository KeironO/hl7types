"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: XAD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .DR import DR
from .SAD import SAD


class XAD(HL7Composite):
    """Extended address (S2.9.51).

    Attributes
    ----------
    xad_1 : SAD | None
        XAD.1 (opt) - street address (SAD) (SAD)

    xad_2 : str | None
        XAD.2 (opt) - other designation (ST)

    xad_3 : str | None
        XAD.3 (opt) - city (ST)

    xad_4 : str | None
        XAD.4 (opt) - state or province (ST)

    xad_5 : str | None
        XAD.5 (opt) - zip or postal code (ST)

    xad_6 : str | None
        XAD.6 (opt) - country (ID)

    xad_7 : str | None
        XAD.7 (opt) - address type (ID)

    xad_8 : str | None
        XAD.8 (opt) - other geographic designation (ST)

    xad_9 : str | None
        XAD.9 (opt) - county/parish code (IS)

    xad_10 : str | None
        XAD.10 (opt) - census tract (IS)

    xad_11 : str | None
        XAD.11 (opt) - address representation code (ID)

    xad_12 : DR | None
        XAD.12 (opt) - address validity range (DR)
    """

    datatype_id = 'XAD'
    version = '2.4'

    xad_1: Optional[SAD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_1",
            "street_address_sad",
            "XAD.1",
        ),
        serialization_alias="XAD.1",
        title="street address (SAD)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SAD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_2",
            "other_designation",
            "XAD.2",
        ),
        serialization_alias="XAD.2",
        title="other designation",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_3",
            "city",
            "XAD.3",
        ),
        serialization_alias="XAD.3",
        title="city",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_4",
            "state_or_province",
            "XAD.4",
        ),
        serialization_alias="XAD.4",
        title="state or province",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_5",
            "zip_or_postal_code",
            "XAD.5",
        ),
        serialization_alias="XAD.5",
        title="zip or postal code",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_6",
            "country",
            "XAD.6",
        ),
        serialization_alias="XAD.6",
        title="country",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_7",
            "address_type",
            "XAD.7",
        ),
        serialization_alias="XAD.7",
        title="address type",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_8",
            "other_geographic_designation",
            "XAD.8",
        ),
        serialization_alias="XAD.8",
        title="other geographic designation",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_9",
            "county_parish_code",
            "XAD.9",
        ),
        serialization_alias="XAD.9",
        title="county/parish code",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_10",
            "census_tract",
            "XAD.10",
        ),
        serialization_alias="XAD.10",
        title="census tract",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_11",
            "address_representation_code",
            "XAD.11",
        ),
        serialization_alias="XAD.11",
        title="address representation code",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xad_12: Optional[DR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xad_12",
            "address_validity_range",
            "XAD.12",
        ),
        serialization_alias="XAD.12",
        title="address validity range",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'DR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
