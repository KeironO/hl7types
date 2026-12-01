"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: RFR
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .NR import NR


class RFR(HL7Composite):
    """Reference range (S2.A.62).

    Attributes
    ----------
    rfr_1 : NR
        RFR.1 (req) - Numeric Range (NR)

    rfr_2 : str | None
        RFR.2 (opt) - Administrative Sex (IS)

    rfr_3 : NR | None
        RFR.3 (opt) - Age Range (NR)

    rfr_4 : NR | None
        RFR.4 (opt) - Gestational Age Range (NR)

    rfr_5 : str | None
        RFR.5 (opt) - Species (ST)

    rfr_6 : str | None
        RFR.6 (opt) - Race/subspecies (ST)

    rfr_7 : str | None
        RFR.7 (opt) - Conditions (TX)
    """

    datatype_id = 'RFR'
    version = '2.6'

    rfr_1: NR = Field(
        validation_alias=AliasChoices(
            "rfr_1",
            "numeric_range",
            "RFR.1",
        ),
        serialization_alias="RFR.1",
        title="Numeric Range",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NR', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rfr_2: Optional[str] = Field(
        default=None,
        max_length=8,
        validation_alias=AliasChoices(
            "rfr_2",
            "administrative_sex",
            "RFR.2",
        ),
        serialization_alias="RFR.2",
        title="Administrative Sex",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rfr_3: Optional[NR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rfr_3",
            "age_range",
            "RFR.3",
        ),
        serialization_alias="RFR.3",
        title="Age Range",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rfr_4: Optional[NR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rfr_4",
            "gestational_age_range",
            "RFR.4",
        ),
        serialization_alias="RFR.4",
        title="Gestational Age Range",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rfr_5: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "rfr_5",
            "species",
            "RFR.5",
        ),
        serialization_alias="RFR.5",
        title="Species",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rfr_6: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "rfr_6",
            "race_subspecies",
            "RFR.6",
        ),
        serialization_alias="RFR.6",
        title="Race/subspecies",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rfr_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rfr_7",
            "conditions",
            "RFR.7",
        ),
        serialization_alias="RFR.7",
        title="Conditions",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
