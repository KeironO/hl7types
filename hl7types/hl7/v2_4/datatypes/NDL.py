"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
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
    """Observing practitioner.

    Attributes
    ----------
    ndl_1 : CNN | None
        NDL.1 (opt) - name (CNN)

    ndl_2 : TS | None
        NDL.2 (opt) - start date/time (TS)

    ndl_3 : TS | None
        NDL.3 (opt) - end date/time (TS)

    ndl_4 : str | None
        NDL.4 (opt) - point of care (IS) (IS)

    ndl_5 : str | None
        NDL.5 (opt) - room (IS)

    ndl_6 : str | None
        NDL.6 (opt) - bed (IS)

    ndl_7 : HD | None
        NDL.7 (opt) - facility (HD) (HD)

    ndl_8 : str | None
        NDL.8 (opt) - location status (IS)

    ndl_9 : str | None
        NDL.9 (opt) - person location type (IS)

    ndl_10 : str | None
        NDL.10 (opt) - building (IS)

    ndl_11 : str | None
        NDL.11 (opt) - floor (IS)
    """

    datatype_id = 'NDL'
    version = '2.4'

    ndl_1: Optional[CNN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_1",
            "name",
            "NDL.1",
        ),
        serialization_alias="NDL.1",
        title="name",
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
        title="start date/time",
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
        title="end date/time",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_4",
            "point_of_care_is",
            "NDL.4",
        ),
        serialization_alias="NDL.4",
        title="point of care (IS)",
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
        title="room",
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
        title="bed",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_7: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_7",
            "facility_hd",
            "NDL.7",
        ),
        serialization_alias="NDL.7",
        title="facility (HD)",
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
        title="location status",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ndl_9",
            "person_location_type",
            "NDL.9",
        ),
        serialization_alias="NDL.9",
        title="person location type",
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
        title="building",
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
        title="floor",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
