"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: NDL
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CNN import CNN
from .HD import HD
from .TS import TS


class NDL(HL7Composite):
    """Name with date and location (S2.A.1.46).

    Attributes
    ----------
    ndl_1 : CNN | None
        NDL.1 (opt) - Name (CNN)

    ndl_2 : TS | None
        NDL.2 (opt) - Start Date/time (TS)

    ndl_3 : TS | None
        NDL.3 (opt) - End Date/time (TS)

    ndl_4 : str | None
        NDL.4 (opt) - Point of Care (IS)

    ndl_5 : str | None
        NDL.5 (opt) - Room (IS)

    ndl_6 : str | None
        NDL.6 (opt) - Bed (IS)

    ndl_7 : HD | None
        NDL.7 (opt) - Facility (HD)

    ndl_8 : str | None
        NDL.8 (opt) - Location Status (IS)

    ndl_9 : str | None
        NDL.9 (opt) - Patient Location Type (IS)

    ndl_10 : str | None
        NDL.10 (opt) - Building (IS)

    ndl_11 : str | None
        NDL.11 (opt) - Floor (IS)
    """

    datatype_id = 'NDL'
    version = '2.5.1'

    ndl_1: Optional[CNN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_1",
            "name",
            "NDL.1",
        ),
        serialization_alias="NDL.1",
        title="Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CNN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_2",
            "start_date_time",
            "NDL.2",
        ),
        serialization_alias="NDL.2",
        title="Start Date/time",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_3: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_3",
            "end_date_time",
            "NDL.3",
        ),
        serialization_alias="NDL.3",
        title="End Date/time",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_4",
            "point_of_care",
            "NDL.4",
        ),
        serialization_alias="NDL.4",
        title="Point of Care",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_5",
            "room",
            "NDL.5",
        ),
        serialization_alias="NDL.5",
        title="Room",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_6",
            "bed",
            "NDL.6",
        ),
        serialization_alias="NDL.6",
        title="Bed",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_7: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_7",
            "facility",
            "NDL.7",
        ),
        serialization_alias="NDL.7",
        title="Facility",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_8",
            "location_status",
            "NDL.8",
        ),
        serialization_alias="NDL.8",
        title="Location Status",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_9",
            "patient_location_type",
            "NDL.9",
        ),
        serialization_alias="NDL.9",
        title="Patient Location Type",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_10",
            "building",
            "NDL.10",
        ),
        serialization_alias="NDL.10",
        title="Building",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_11",
            "floor",
            "NDL.11",
        ),
        serialization_alias="NDL.11",
        title="Floor",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
