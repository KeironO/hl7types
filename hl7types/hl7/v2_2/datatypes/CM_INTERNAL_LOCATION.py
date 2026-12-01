"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_INTERNAL_LOCATION
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CM_INTERNAL_LOCATION(HL7Composite):
    """Cm für ortsangaben im krankenhaus.

    Attributes
    ----------
    cm_internal_location_1 : str | None
        CM_INTERNAL_LOCATION.1 (opt) - nurse unit (Station) (ID)

    cm_internal_location_2 : str | None
        CM_INTERNAL_LOCATION.2 (opt) - Room (ID)

    cm_internal_location_3 : str | None
        CM_INTERNAL_LOCATION.3 (opt) - Bed (ID)

    cm_internal_location_4 : str | None
        CM_INTERNAL_LOCATION.4 (opt) - Facility ID (ID)

    cm_internal_location_5 : str | None
        CM_INTERNAL_LOCATION.5 (opt) - Bed Status (ID)

    cm_internal_location_6 : str | None
        CM_INTERNAL_LOCATION.6 (opt) - Etage (ID)

    cm_internal_location_7 : str | None
        CM_INTERNAL_LOCATION.7 (opt) - Klinik (ID)

    cm_internal_location_8 : str | None
        CM_INTERNAL_LOCATION.8 (opt) - Zentrum (ID)
    """

    datatype_id = 'CM_INTERNAL_LOCATION'
    version = '2.2'

    cm_internal_location_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_internal_location_1",
            "nurse_unit_station",
            "CM_INTERNAL_LOCATION.1",
        ),
        serialization_alias="CM_INTERNAL_LOCATION.1",
        title="nurse unit (Station)",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_internal_location_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_internal_location_2",
            "room",
            "CM_INTERNAL_LOCATION.2",
        ),
        serialization_alias="CM_INTERNAL_LOCATION.2",
        title="Room",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_internal_location_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_internal_location_3",
            "bed",
            "CM_INTERNAL_LOCATION.3",
        ),
        serialization_alias="CM_INTERNAL_LOCATION.3",
        title="Bed",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_internal_location_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_internal_location_4",
            "facility_id",
            "CM_INTERNAL_LOCATION.4",
        ),
        serialization_alias="CM_INTERNAL_LOCATION.4",
        title="Facility ID",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_internal_location_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_internal_location_5",
            "bed_status",
            "CM_INTERNAL_LOCATION.5",
        ),
        serialization_alias="CM_INTERNAL_LOCATION.5",
        title="Bed Status",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_internal_location_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_internal_location_6",
            "etage",
            "CM_INTERNAL_LOCATION.6",
        ),
        serialization_alias="CM_INTERNAL_LOCATION.6",
        title="Etage",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_internal_location_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_internal_location_7",
            "klinik",
            "CM_INTERNAL_LOCATION.7",
        ),
        serialization_alias="CM_INTERNAL_LOCATION.7",
        title="Klinik",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_internal_location_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_internal_location_8",
            "zentrum",
            "CM_INTERNAL_LOCATION.8",
        ),
        serialization_alias="CM_INTERNAL_LOCATION.8",
        title="Zentrum",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
