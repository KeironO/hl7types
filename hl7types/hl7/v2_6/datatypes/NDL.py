"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: NDL
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Composite

from .CNN import CNN
from .HD import HD

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class NDL(HL7Composite):
    """Name with date and location (S2.A.46).

    Attributes
    ----------
    ndl_1 : CNN | None
        NDL.1 (opt) - Name (CNN)

    ndl_2 : str | None
        NDL.2 (opt) - Start Date/time (DTM)

    ndl_3 : str | None
        NDL.3 (opt) - End Date/time (DTM)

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
    version = '2.6'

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

    ndl_2: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "ndl_2",
            "start_date_time",
            "NDL.2",
        ),
        serialization_alias="NDL.2",
        title="Start Date/time",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_3: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "ndl_3",
            "end_date_time",
            "NDL.3",
        ),
        serialization_alias="NDL.3",
        title="End Date/time",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ndl_4: Optional[str] = Field(
        default=None,
        max_length=20,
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
        max_length=20,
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
        max_length=20,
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
        max_length=20,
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
        max_length=20,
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
        max_length=20,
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
        max_length=20,
        validation_alias=AliasChoices(
            "ndl_11",
            "floor",
            "NDL.11",
        ),
        serialization_alias="NDL.11",
        title="Floor",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("ndl_2", "ndl_3", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
