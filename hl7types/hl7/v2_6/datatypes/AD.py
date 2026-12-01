"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: AD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class AD(HL7Composite):
    """Address (S2.A.1).

    Attributes
    ----------
    ad_1 : str | None
        AD.1 (opt) - Street Address (ST)

    ad_2 : str | None
        AD.2 (opt) - Other Designation (ST)

    ad_3 : str | None
        AD.3 (opt) - City (ST)

    ad_4 : str | None
        AD.4 (opt) - State or Province (ST)

    ad_5 : str | None
        AD.5 (opt) - Zip or Postal Code (ST)

    ad_6 : str | None
        AD.6 (opt) - Country (ID)

    ad_7 : str | None
        AD.7 (opt) - Address Type (ID)

    ad_8 : str | None
        AD.8 (opt) - Other Geographic Designation (ST)
    """

    datatype_id = 'AD'
    version = '2.6'

    ad_1: Optional[str] = Field(
        default=None,
        max_length=120,
        validation_alias=AliasChoices(
            "ad_1",
            "street_address",
            "AD.1",
        ),
        serialization_alias="AD.1",
        title="Street Address",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ad_2: Optional[str] = Field(
        default=None,
        max_length=120,
        validation_alias=AliasChoices(
            "ad_2",
            "other_designation",
            "AD.2",
        ),
        serialization_alias="AD.2",
        title="Other Designation",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ad_3: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "ad_3",
            "city",
            "AD.3",
        ),
        serialization_alias="AD.3",
        title="City",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ad_4: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "ad_4",
            "state_or_province",
            "AD.4",
        ),
        serialization_alias="AD.4",
        title="State or Province",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ad_5: Optional[str] = Field(
        default=None,
        max_length=12,
        validation_alias=AliasChoices(
            "ad_5",
            "zip_or_postal_code",
            "AD.5",
        ),
        serialization_alias="AD.5",
        title="Zip or Postal Code",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ad_6: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "ad_6",
            "country",
            "AD.6",
        ),
        serialization_alias="AD.6",
        title="Country",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ad_7: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "ad_7",
            "address_type",
            "AD.7",
        ),
        serialization_alias="AD.7",
        title="Address Type",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ad_8: Optional[str] = Field(
        default=None,
        max_length=50,
        validation_alias=AliasChoices(
            "ad_8",
            "other_geographic_designation",
            "AD.8",
        ),
        serialization_alias="AD.8",
        title="Other Geographic Designation",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
