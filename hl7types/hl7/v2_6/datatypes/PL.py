"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: PL
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .EI import EI
from .HD import HD


class PL(HL7Composite):
    """Person location (S2.A.53).

    Attributes
    ----------
    pl_1 : str | None
        PL.1 (opt) - Point of Care (IS)

    pl_2 : str | None
        PL.2 (opt) - Room (IS)

    pl_3 : str | None
        PL.3 (opt) - Bed (IS)

    pl_4 : HD | None
        PL.4 (opt) - Facility (HD)

    pl_5 : str | None
        PL.5 (opt) - Location Status (IS)

    pl_6 : str | None
        PL.6 (opt) - Person Location Type (IS)

    pl_7 : str | None
        PL.7 (opt) - Building (IS)

    pl_8 : str | None
        PL.8 (opt) - Floor (IS)

    pl_9 : str | None
        PL.9 (opt) - Location Description (ST)

    pl_10 : EI | None
        PL.10 (opt) - Comprehensive Location Identifier (EI)

    pl_11 : HD | None
        PL.11 (opt) - Assigning Authority for Location (HD)
    """

    datatype_id = 'PL'
    version = '2.6'

    pl_1: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "pl_1",
            "point_of_care",
            "PL.1",
        ),
        serialization_alias="PL.1",
        title="Point of Care",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_2: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "pl_2",
            "room",
            "PL.2",
        ),
        serialization_alias="PL.2",
        title="Room",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_3: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "pl_3",
            "bed",
            "PL.3",
        ),
        serialization_alias="PL.3",
        title="Bed",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_4: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pl_4",
            "facility",
            "PL.4",
        ),
        serialization_alias="PL.4",
        title="Facility",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_5: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "pl_5",
            "location_status",
            "PL.5",
        ),
        serialization_alias="PL.5",
        title="Location Status",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_6: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "pl_6",
            "person_location_type",
            "PL.6",
        ),
        serialization_alias="PL.6",
        title="Person Location Type",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_7: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "pl_7",
            "building",
            "PL.7",
        ),
        serialization_alias="PL.7",
        title="Building",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_8: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "pl_8",
            "floor",
            "PL.8",
        ),
        serialization_alias="PL.8",
        title="Floor",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_9: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "pl_9",
            "location_description",
            "PL.9",
        ),
        serialization_alias="PL.9",
        title="Location Description",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_10: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pl_10",
            "comprehensive_location_identifier",
            "PL.10",
        ),
        serialization_alias="PL.10",
        title="Comprehensive Location Identifier",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pl_11: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pl_11",
            "assigning_authority_for_location",
            "PL.11",
        ),
        serialization_alias="PL.11",
        title="Assigning Authority for Location",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
