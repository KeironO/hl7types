"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_RFR
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_RFR(HL7Composite):
    """Reference range.

    Attributes
    ----------
    cm_rfr_1 : str | None
        CM_RFR.1 (opt) - reference range (CM)

    cm_rfr_2 : str | None
        CM_RFR.2 (opt) - sex (IS)

    cm_rfr_3 : str | None
        CM_RFR.3 (opt) - age range (CM)

    cm_rfr_4 : str | None
        CM_RFR.4 (opt) - age gestation (CM)

    cm_rfr_5 : str | None
        CM_RFR.5 (opt) - species (TX)

    cm_rfr_6 : str | None
        CM_RFR.6 (opt) - race/subspecies (ST)

    cm_rfr_7 : str | None
        CM_RFR.7 (opt) - conditions (TX)
    """

    datatype_id = 'CM_RFR'
    version = '2.3'

    cm_rfr_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_1",
            "reference_range",
            "CM_RFR.1",
        ),
        serialization_alias="CM_RFR.1",
        title="reference range",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_2",
            "sex",
            "CM_RFR.2",
        ),
        serialization_alias="CM_RFR.2",
        title="sex",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_3",
            "age_range",
            "CM_RFR.3",
        ),
        serialization_alias="CM_RFR.3",
        title="age range",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_4",
            "age_gestation",
            "CM_RFR.4",
        ),
        serialization_alias="CM_RFR.4",
        title="age gestation",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_5",
            "species",
            "CM_RFR.5",
        ),
        serialization_alias="CM_RFR.5",
        title="species",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_6",
            "race_subspecies",
            "CM_RFR.6",
        ),
        serialization_alias="CM_RFR.6",
        title="race/subspecies",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_7",
            "conditions",
            "CM_RFR.7",
        ),
        serialization_alias="CM_RFR.7",
        title="conditions",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
