"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: AIS
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TS import TS

_RE_SI = re.compile(r'\d*')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class AIS(HL7Segment):
    """Appointment Information - Service (S10.6.4).

    Attributes
    ----------
    ais_1 : str
        AIS.1 - Set ID - AIS (SI) R S10.6.4.1

    ais_2 : str | None
        AIS.2 - Segment Action Code (ID) C S10.6.7.2 | 0206 - Segment action code

    ais_3 : CE
        AIS.3 - Universal Service Identifier (CE) R S13.4.10.1

    ais_4 : TS | None
        AIS.4 - Start Date/Time (TS) C S13.4.12.3

    ais_5 : str | None
        AIS.5 - Start Date/Time Offset (NM) C S10.6.7.7

    ais_6 : CE | None
        AIS.6 - Start Date/Time Offset Units (CE) C S10.6.7.8

    ais_7 : str | None
        AIS.7 - Duration (NM) O S10.6.7.9

    ais_8 : CE | None
        AIS.8 - Duration Units (CE) O S10.6.7.10

    ais_9 : str | None
        AIS.9 - Allow Substitution Code (IS) C S10.6.7.11 | 0279 - Allow substitution codes

    ais_10 : CE | None
        AIS.10 - Filler Status Code (CE) C S10.6.7.12 | 0278 - Filler status codes

    ais_11 : list[CE] | None
        AIS.11 - Placer Supplemental Service Information (CE) O rep S10.6.4.11 | 0411 - Supplemental service information values

    ais_12 : list[CE] | None
        AIS.12 - Filler Supplemental Service Information (CE) O rep S10.6.4.12 | 0411 - Supplemental service information values
    """

    segment_id = 'AIS'
    version = '2.4'

    ais_1: str = Field(
        validation_alias=AliasChoices(
            "ais_1",
            "set_id_ais",
            "AIS.1",
        ),
        serialization_alias="AIS.1",
        title="Set ID - AIS",
        description="R | Item #00890 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    ais_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_2",
            "segment_action_code",
            "AIS.2",
        ),
        serialization_alias="AIS.2",
        title="Segment Action Code",
        description=(
            "C | Item #00763 | Table 0206 - Segment action code | LEN:3"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ais_3: CE = Field(
        validation_alias=AliasChoices(
            "ais_3",
            "universal_service_identifier",
            "AIS.3",
        ),
        serialization_alias="AIS.3",
        title="Universal Service Identifier",
        description="R | Item #00238",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    ais_4: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_4",
            "start_date_time",
            "AIS.4",
        ),
        serialization_alias="AIS.4",
        title="Start Date/Time",
        description="C | Item #01202",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ais_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_5",
            "start_date_time_offset",
            "AIS.5",
        ),
        serialization_alias="AIS.5",
        title="Start Date/Time Offset",
        description="C | Item #00891 | LEN:20",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ais_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_6",
            "start_date_time_offset_units",
            "AIS.6",
        ),
        serialization_alias="AIS.6",
        title="Start Date/Time Offset Units",
        description="C | Item #00892",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ais_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_7",
            "duration",
            "AIS.7",
        ),
        serialization_alias="AIS.7",
        title="Duration",
        description="O | Item #00893 | LEN:20",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ais_8: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_8",
            "duration_units",
            "AIS.8",
        ),
        serialization_alias="AIS.8",
        title="Duration Units",
        description="O | Item #00894",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ais_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_9",
            "allow_substitution_code",
            "AIS.9",
        ),
        serialization_alias="AIS.9",
        title="Allow Substitution Code",
        description=(
            "C | Item #00895 | Table 0279 - Allow substitution codes | LEN:10"
        ),
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ais_10: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_10",
            "filler_status_code",
            "AIS.10",
        ),
        serialization_alias="AIS.10",
        title="Filler Status Code",
        description="C | Item #00889 | Table 0278 - Filler status codes",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ais_11: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_11",
            "placer_supplemental_service_information",
            "AIS.11",
        ),
        serialization_alias="AIS.11",
        title="Placer Supplemental Service Information",
        description=(
            "O | Item #01474 | Table 0411 - Supplemental service information "
            "values"
        ),
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    ais_12: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ais_12",
            "filler_supplemental_service_information",
            "AIS.12",
        ),
        serialization_alias="AIS.12",
        title="Filler Supplemental Service Information",
        description=(
            "O | Item #01475 | Table 0411 - Supplemental service information "
            "values"
        ),
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    @field_validator("ais_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    @field_validator("ais_5", "ais_7", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
