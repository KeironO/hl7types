"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OBX
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.EI import EI
from ..datatypes.TS import TS
from ..datatypes.XAD import XAD
from ..datatypes.XCN import XCN
from ..datatypes.XON import XON

_RE_SI = re.compile(r'\d*')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class OBX(HL7Segment):
    """Observation/Result (S7.4.2).

    Attributes
    ----------
    obx_1 : str | None
        OBX.1 - Set ID - OBX (SI) O S7.4.2.1

    obx_2 : str | None
        OBX.2 - Value Type (ID) C S7.4.2.2 | 0125 - Value type

    obx_3 : CE
        OBX.3 - Observation Identifier (CE) R S7.4.2.3

    obx_4 : str | None
        OBX.4 - Observation Sub-ID (ST) C S7.4.2.4

    obx_5 : list[str] | None
        OBX.5 - Observation Value (var) C rep S7.4.2.5

    obx_6 : CE | None
        OBX.6 - Units (CE) O S7.4.2.6

    obx_7 : str | None
        OBX.7 - References Range (ST) O S7.4.2.7

    obx_8 : list[str] | None
        OBX.8 - Abnormal Flags (IS) O rep S7.4.2.8 | 0078 - Abnormal flags

    obx_9 : str | None
        OBX.9 - Probability (NM) O S7.4.2.9

    obx_10 : list[str] | None
        OBX.10 - Nature of Abnormal Test (ID) O rep S7.4.2.10 | 0080 - Nature of Abnormal Testing

    obx_11 : str
        OBX.11 - Observation Result Status (ID) R S7.4.2.11 | 0085 - Observation result status codes interpretation

    obx_12 : TS | None
        OBX.12 - Effective Date of Reference Range Values (TS) O S7.4.2.12

    obx_13 : str | None
        OBX.13 - User Defined Access Checks (ST) O S7.4.2.13

    obx_14 : TS | None
        OBX.14 - Date/Time of the Observation (TS) O S7.4.2.14

    obx_15 : CE | None
        OBX.15 - Producer's Reference (CE) O S7.4.2.15

    obx_16 : list[XCN] | None
        OBX.16 - Responsible Observer (XCN) O rep S7.4.2.16

    obx_17 : list[CE] | None
        OBX.17 - Observation Method (CE) O rep S7.4.2.17

    obx_18 : list[EI] | None
        OBX.18 - Equipment Instance Identifier (EI) O rep S7.4.2.18

    obx_19 : TS | None
        OBX.19 - Date/Time of the Analysis (TS) O S7.4.2.19

    obx_20 : XON | None
        OBX.20 - Performing Organization Name (XON) NA

    obx_21 : XAD | None
        OBX.21 - Performing Organization Address (XAD) NA

    obx_22 : XCN | None
        OBX.22 - Performing Organization Medical Director (XCN) NA
    """

    segment_id = 'OBX'
    version = '2.5.1'

    obx_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_1",
            "set_id_obx",
            "OBX.1",
        ),
        serialization_alias="OBX.1",
        title="Set ID - OBX",
        description="O | Item #00569 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_2",
            "value_type",
            "OBX.2",
        ),
        serialization_alias="OBX.2",
        title="Value Type",
        description="C | Item #00570 | Table 0125 - Value type | LEN:2",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_3: CE = Field(
        validation_alias=AliasChoices(
            "obx_3",
            "observation_identifier",
            "OBX.3",
        ),
        serialization_alias="OBX.3",
        title="Observation Identifier",
        description="R | Item #00571",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    obx_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_4",
            "observation_sub_id",
            "OBX.4",
        ),
        serialization_alias="OBX.4",
        title="Observation Sub-ID",
        description="C | Item #00572 | LEN:20",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_5: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_5",
            "observation_value",
            "OBX.5",
        ),
        serialization_alias="OBX.5",
        title="Observation Value",
        description="C | Item #00573",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'var', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    obx_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_6",
            "units",
            "OBX.6",
        ),
        serialization_alias="OBX.6",
        title="Units",
        description="O | Item #00574",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_7",
            "references_range",
            "OBX.7",
        ),
        serialization_alias="OBX.7",
        title="References Range",
        description="O | Item #00575 | LEN:60",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_8: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_8",
            "abnormal_flags",
            "OBX.8",
        ),
        serialization_alias="OBX.8",
        title="Abnormal Flags",
        description="O | Item #00576 | Table 0078 - Abnormal flags | LEN:5",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    obx_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_9",
            "probability",
            "OBX.9",
        ),
        serialization_alias="OBX.9",
        title="Probability",
        description="O | Item #00577 | LEN:5",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_10: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_10",
            "nature_of_abnormal_test",
            "OBX.10",
        ),
        serialization_alias="OBX.10",
        title="Nature of Abnormal Test",
        description=(
            "O | Item #00578 | Table 0080 - Nature of Abnormal Testing | LEN:2"
        ),
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    obx_11: str = Field(
        validation_alias=AliasChoices(
            "obx_11",
            "observation_result_status",
            "OBX.11",
        ),
        serialization_alias="OBX.11",
        title="Observation Result Status",
        description=(
            "R | Item #00579 | Table 0085 - Observation result status codes "
            "interpretation | LEN:1"
        ),
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    obx_12: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_12",
            "effective_date_of_reference_range_values",
            "OBX.12",
        ),
        serialization_alias="OBX.12",
        title="Effective Date of Reference Range Values",
        description="O | Item #00580",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_13",
            "user_defined_access_checks",
            "OBX.13",
        ),
        serialization_alias="OBX.13",
        title="User Defined Access Checks",
        description="O | Item #00581 | LEN:20",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_14: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_14",
            "date_time_of_the_observation",
            "OBX.14",
        ),
        serialization_alias="OBX.14",
        title="Date/Time of the Observation",
        description="O | Item #00582",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_15: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_15",
            "producer_s_reference",
            "OBX.15",
        ),
        serialization_alias="OBX.15",
        title="Producer's Reference",
        description="O | Item #00583",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_16: Optional[List[XCN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_16",
            "responsible_observer",
            "OBX.16",
        ),
        serialization_alias="OBX.16",
        title="Responsible Observer",
        description="O | Item #00584",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    obx_17: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_17",
            "observation_method",
            "OBX.17",
        ),
        serialization_alias="OBX.17",
        title="Observation Method",
        description="O | Item #00936",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    obx_18: Optional[List[EI]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_18",
            "equipment_instance_identifier",
            "OBX.18",
        ),
        serialization_alias="OBX.18",
        title="Equipment Instance Identifier",
        description="O | Item #01479",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    obx_19: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_19",
            "date_time_of_the_analysis",
            "OBX.19",
        ),
        serialization_alias="OBX.19",
        title="Date/Time of the Analysis",
        description="O | Item #01480",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_20: Optional[XON] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_20",
            "performing_organization_name",
            "OBX.20",
        ),
        serialization_alias="OBX.20",
        title="Performing Organization Name",
        description="NA | Item #09999",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'XON', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_21: Optional[XAD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_21",
            "performing_organization_address",
            "OBX.21",
        ),
        serialization_alias="OBX.21",
        title="Performing Organization Address",
        description="NA | Item #09999",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    obx_22: Optional[XCN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "obx_22",
            "performing_organization_medical_director",
            "OBX.22",
        ),
        serialization_alias="OBX.22",
        title="Performing Organization Medical Director",
        description="NA | Item #09999",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("obx_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    @field_validator("obx_9", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
