"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_RFR
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE


class CM_RFR(HL7Composite):
    """Reference range.

    Attributes
    ----------
    cm_rfr_1 : CE | None
        CM_RFR.1 (opt) - Reference Range (CE)

    cm_rfr_2 : str | None
        CM_RFR.2 (opt) - Sex (ID)

    cm_rfr_3 : CE | None
        CM_RFR.3 (opt) - Age Range (CE)

    cm_rfr_4 : CE | None
        CM_RFR.4 (opt) - Gestational Age Range (CE)

    cm_rfr_5 : str | None
        CM_RFR.5 (opt) - Species (ST)

    cm_rfr_6 : str | None
        CM_RFR.6 (opt) - Race / Subspecies (ID)

    cm_rfr_7 : str | None
        CM_RFR.7 (opt) - Text Condition (ST)
    """

    datatype_id = 'CM_RFR'
    version = '2.2'

    cm_rfr_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_1",
            "reference_range",
            "CM_RFR.1",
        ),
        serialization_alias="CM_RFR.1",
        title="Reference Range",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_2",
            "sex",
            "CM_RFR.2",
        ),
        serialization_alias="CM_RFR.2",
        title="Sex",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_3",
            "age_range",
            "CM_RFR.3",
        ),
        serialization_alias="CM_RFR.3",
        title="Age Range",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_4",
            "gestational_age_range",
            "CM_RFR.4",
        ),
        serialization_alias="CM_RFR.4",
        title="Gestational Age Range",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_5",
            "species",
            "CM_RFR.5",
        ),
        serialization_alias="CM_RFR.5",
        title="Species",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_6",
            "race_subspecies",
            "CM_RFR.6",
        ),
        serialization_alias="CM_RFR.6",
        title="Race / Subspecies",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_rfr_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_rfr_7",
            "text_condition",
            "CM_RFR.7",
        ),
        serialization_alias="CM_RFR.7",
        title="Text Condition",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
