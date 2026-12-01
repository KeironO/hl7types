"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: AIG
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


class AIG(HL7Segment):
    """AIG - appointment information - general resource segment (S10.5.5).

    Attributes
    ----------
    aig_1 : str
        AIG.1 - Set ID - AIG (SI) R S10.5.5.1

    aig_2 : str | None
        AIG.2 - Segment Action Code (ID) C S10.5.7.2 | 0206 - Segment action code

    aig_3 : CE | None
        AIG.3 - Resource ID (CE) C S10.5.5.3

    aig_4 : CE
        AIG.4 - Resource Type (CE) R S10.5.5.4

    aig_5 : list[CE] | None
        AIG.5 - Resource Group (CE) O rep S10.5.7.5

    aig_6 : str | None
        AIG.6 - Resource Quantity (NM) O S10.5.5.6

    aig_7 : CE | None
        AIG.7 - Resource Quantity Units (CE) O S10.5.5.7

    aig_8 : TS | None
        AIG.8 - Start Date/Time (TS) C S10.5.7.6

    aig_9 : str | None
        AIG.9 - Start Date/Time Offset (NM) C S10.5.7.7

    aig_10 : CE | None
        AIG.10 - Start Date/Time Offset Units (CE) C S10.5.7.8

    aig_11 : str | None
        AIG.11 - Duration (NM) O S10.5.7.9

    aig_12 : CE | None
        AIG.12 - Duration Units (CE) O S10.5.7.10

    aig_13 : str | None
        AIG.13 - Allow Substitution Code (IS) C S10.5.7.11 | 0279 - Allow substitution codes

    aig_14 : CE | None
        AIG.14 - Filler Status Code (CE) C S10.5.7.12 | 0278 - Filler status codes
    """

    segment_id = 'AIG'
    version = '2.3.1'

    aig_1: str = Field(
        validation_alias=AliasChoices(
            "aig_1",
            "set_id_aig",
            "AIG.1",
        ),
        serialization_alias="AIG.1",
        title="Set ID - AIG",
        description="R | Item #00896 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    aig_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_2",
            "segment_action_code",
            "AIG.2",
        ),
        serialization_alias="AIG.2",
        title="Segment Action Code",
        description=(
            "C | Item #00763 | Table 0206 - Segment action code | LEN:3"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_3",
            "resource_id",
            "AIG.3",
        ),
        serialization_alias="AIG.3",
        title="Resource ID",
        description="C | Item #00897",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_4: CE = Field(
        validation_alias=AliasChoices(
            "aig_4",
            "resource_type",
            "AIG.4",
        ),
        serialization_alias="AIG.4",
        title="Resource Type",
        description="R | Item #00898",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    aig_5: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_5",
            "resource_group",
            "AIG.5",
        ),
        serialization_alias="AIG.5",
        title="Resource Group",
        description="O | Item #00899",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    aig_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_6",
            "resource_quantity",
            "AIG.6",
        ),
        serialization_alias="AIG.6",
        title="Resource Quantity",
        description="O | Item #00900 | LEN:5",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_7: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_7",
            "resource_quantity_units",
            "AIG.7",
        ),
        serialization_alias="AIG.7",
        title="Resource Quantity Units",
        description="O | Item #00901",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_8: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_8",
            "start_date_time",
            "AIG.8",
        ),
        serialization_alias="AIG.8",
        title="Start Date/Time",
        description="C | Item #01202",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_9",
            "start_date_time_offset",
            "AIG.9",
        ),
        serialization_alias="AIG.9",
        title="Start Date/Time Offset",
        description="C | Item #00891 | LEN:20",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_10: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_10",
            "start_date_time_offset_units",
            "AIG.10",
        ),
        serialization_alias="AIG.10",
        title="Start Date/Time Offset Units",
        description="C | Item #00892",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_11",
            "duration",
            "AIG.11",
        ),
        serialization_alias="AIG.11",
        title="Duration",
        description="O | Item #00893 | LEN:20",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_12: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_12",
            "duration_units",
            "AIG.12",
        ),
        serialization_alias="AIG.12",
        title="Duration Units",
        description="O | Item #00894",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_13",
            "allow_substitution_code",
            "AIG.13",
        ),
        serialization_alias="AIG.13",
        title="Allow Substitution Code",
        description=(
            "C | Item #00895 | Table 0279 - Allow substitution codes | LEN:10"
        ),
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    aig_14: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "aig_14",
            "filler_status_code",
            "AIG.14",
        ),
        serialization_alias="AIG.14",
        title="Filler Status Code",
        description="C | Item #00889 | Table 0278 - Filler status codes",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("aig_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    @field_validator("aig_6", "aig_9", "aig_11", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
