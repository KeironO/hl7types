"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: LA1
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .AD import AD
from .HD import HD


class LA1(HL7Composite):
    """Location with address variation 1 (S2.A.38).

    Attributes
    ----------
    la1_1 : str | None
        LA1.1 (opt) - Point of Care (IS)

    la1_2 : str | None
        LA1.2 (opt) - Room (IS)

    la1_3 : str | None
        LA1.3 (opt) - Bed (IS)

    la1_4 : HD | None
        LA1.4 (opt) - Facility (HD)

    la1_5 : str | None
        LA1.5 (opt) - Location Status (IS)

    la1_6 : str | None
        LA1.6 (opt) - Patient Location Type (IS)

    la1_7 : str | None
        LA1.7 (opt) - Building (IS)

    la1_8 : str | None
        LA1.8 (opt) - Floor (IS)

    la1_9 : AD | None
        LA1.9 (opt) - Address (AD)
    """

    datatype_id = 'LA1'
    version = '2.6'

    la1_1: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "la1_1",
            "point_of_care",
            "LA1.1",
        ),
        serialization_alias="LA1.1",
        title="Point of Care",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la1_2: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "la1_2",
            "room",
            "LA1.2",
        ),
        serialization_alias="LA1.2",
        title="Room",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la1_3: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "la1_3",
            "bed",
            "LA1.3",
        ),
        serialization_alias="LA1.3",
        title="Bed",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la1_4: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la1_4",
            "facility",
            "LA1.4",
        ),
        serialization_alias="LA1.4",
        title="Facility",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la1_5: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "la1_5",
            "location_status",
            "LA1.5",
        ),
        serialization_alias="LA1.5",
        title="Location Status",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la1_6: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "la1_6",
            "patient_location_type",
            "LA1.6",
        ),
        serialization_alias="LA1.6",
        title="Patient Location Type",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la1_7: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "la1_7",
            "building",
            "LA1.7",
        ),
        serialization_alias="LA1.7",
        title="Building",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la1_8: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "la1_8",
            "floor",
            "LA1.8",
        ),
        serialization_alias="LA1.8",
        title="Floor",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    la1_9: Optional[AD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "la1_9",
            "address",
            "LA1.9",
        ),
        serialization_alias="LA1.9",
        title="Address",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'AD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
