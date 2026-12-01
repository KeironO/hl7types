"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: PRT
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.CNE import CNE
from ..datatypes.CWE import CWE
from ..datatypes.EI import EI
from ..datatypes.PL import PL
from ..datatypes.XAD import XAD
from ..datatypes.XCN import XCN
from ..datatypes.XON import XON
from ..datatypes.XTN import XTN

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class PRT(HL7Segment):
    """Participation Information (S7.4.4).

    Attributes
    ----------
    prt_1 : EI | None
        PRT.1 - Participation Instance ID (EI) C S7.4.4.1

    prt_2 : str
        PRT.2 - Action Code (ID) R S4.A.9.2 | 0206 - Segment Action Code

    prt_3 : CWE | None
        PRT.3 - Action Reason (CWE) O S7.4.4.3

    prt_4 : CWE
        PRT.4 - Participation (CWE) R S7.4.4.4 | 0912 - Participation

    prt_5 : list[XCN] | None
        PRT.5 - Participation Person (XCN) C rep S7.4.4.5

    prt_6 : CWE | None
        PRT.6 - Participation Person Provider Type (CWE) C S7.4.4.6

    prt_7 : CWE | None
        PRT.7 - Participant Organization Unit Type (CWE) C S7.4.4.7 | 0406 - Organization Unit Type

    prt_8 : list[XON] | None
        PRT.8 - Participation Organization (XON) C rep S7.4.4.8

    prt_9 : list[PL] | None
        PRT.9 - Participant Location (PL) C rep S7.4.4.9

    prt_10 : list[EI] | None
        PRT.10 - Participation Device (EI) C rep S7.4.4.10

    prt_11 : str | None
        PRT.11 - Participation Begin Date/Time (arrival time) (DTM) O S7.4.4.11

    prt_12 : str | None
        PRT.12 - Participation End Date/Time (departure time) (DTM) O S7.4.4.12

    prt_13 : CWE | None
        PRT.13 - Participation Qualitative Duration (CWE) O S7.4.4.13

    prt_14 : list[XAD] | None
        PRT.14 - Participation Address (XAD) C rep S7.4.4.14

    prt_15 : list[XTN] | None
        PRT.15 - Participant Telecommunication Address (XTN) O rep S7.4.4.15

    prt_16 : EI | None
        PRT.16 - Participant Device Identifier (EI) O S7.4.4.16

    prt_17 : str | None
        PRT.17 - Participant Device Manufacture Date (DTM) O S7.4.4.17

    prt_18 : str | None
        PRT.18 - Participant Device Expiry Date (DTM) O S7.4.4.18

    prt_19 : str | None
        PRT.19 - Participant Device Lot Number (ST) O S7.4.4.19

    prt_20 : str | None
        PRT.20 - Participant Device Serial Number (ST) O S7.4.4.20

    prt_21 : EI | None
        PRT.21 - Participant Device Donation Identification (EI) O S7.4.4.21

    prt_22 : CNE | None
        PRT.22 - Participation Device Type (CNE) C S7.4.4.22
    """

    segment_id = 'PRT'
    version = '2.8.2'

    prt_1: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_1",
            "participation_instance_id",
            "PRT.1",
        ),
        serialization_alias="PRT.1",
        title="Participation Instance ID",
        description="C | Item #02379",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_2: str = Field(
        validation_alias=AliasChoices(
            "prt_2",
            "action_code",
            "PRT.2",
        ),
        serialization_alias="PRT.2",
        title="Action Code",
        description="R | Item #00816 | Table 0206 - Segment Action Code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    prt_3: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_3",
            "action_reason",
            "PRT.3",
        ),
        serialization_alias="PRT.3",
        title="Action Reason",
        description="O | Item #02380",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_4: CWE = Field(
        validation_alias=AliasChoices(
            "prt_4",
            "participation",
            "PRT.4",
        ),
        serialization_alias="PRT.4",
        title="Participation",
        description="R | Item #02381 | Table 0912 - Participation",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    prt_5: Optional[List[XCN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_5",
            "participation_person",
            "PRT.5",
        ),
        serialization_alias="PRT.5",
        title="Participation Person",
        description="C | Item #02382",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prt_6: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_6",
            "participation_person_provider_type",
            "PRT.6",
        ),
        serialization_alias="PRT.6",
        title="Participation Person Provider Type",
        description="C | Item #02383",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_7: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_7",
            "participant_organization_unit_type",
            "PRT.7",
        ),
        serialization_alias="PRT.7",
        title="Participant Organization Unit Type",
        description="C | Item #02384 | Table 0406 - Organization Unit Type",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_8: Optional[List[XON]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_8",
            "participation_organization",
            "PRT.8",
        ),
        serialization_alias="PRT.8",
        title="Participation Organization",
        description="C | Item #02385",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'XON', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prt_9: Optional[List[PL]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_9",
            "participant_location",
            "PRT.9",
        ),
        serialization_alias="PRT.9",
        title="Participant Location",
        description="C | Item #02386",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'PL', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prt_10: Optional[List[EI]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_10",
            "participation_device",
            "PRT.10",
        ),
        serialization_alias="PRT.10",
        title="Participation Device",
        description="C | Item #02348",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prt_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_11",
            "participation_begin_date_time_arrival_time",
            "PRT.11",
        ),
        serialization_alias="PRT.11",
        title="Participation Begin Date/Time (arrival time)",
        description="O | Item #02387",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_12",
            "participation_end_date_time_departure_time",
            "PRT.12",
        ),
        serialization_alias="PRT.12",
        title="Participation End Date/Time (departure time)",
        description="O | Item #02388",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_13: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_13",
            "participation_qualitative_duration",
            "PRT.13",
        ),
        serialization_alias="PRT.13",
        title="Participation Qualitative Duration",
        description="O | Item #02389",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_14: Optional[List[XAD]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_14",
            "participation_address",
            "PRT.14",
        ),
        serialization_alias="PRT.14",
        title="Participation Address",
        description="C | Item #02390",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prt_15: Optional[List[XTN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_15",
            "participant_telecommunication_address",
            "PRT.15",
        ),
        serialization_alias="PRT.15",
        title="Participant Telecommunication Address",
        description="O | Item #02391",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'XTN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prt_16: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_16",
            "participant_device_identifier",
            "PRT.16",
        ),
        serialization_alias="PRT.16",
        title="Participant Device Identifier",
        description="O | Item #03476",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_17: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_17",
            "participant_device_manufacture_date",
            "PRT.17",
        ),
        serialization_alias="PRT.17",
        title="Participant Device Manufacture Date",
        description="O | Item #03477",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_18: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_18",
            "participant_device_expiry_date",
            "PRT.18",
        ),
        serialization_alias="PRT.18",
        title="Participant Device Expiry Date",
        description="O | Item #03478",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_19: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_19",
            "participant_device_lot_number",
            "PRT.19",
        ),
        serialization_alias="PRT.19",
        title="Participant Device Lot Number",
        description="O | Item #03479",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_20: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_20",
            "participant_device_serial_number",
            "PRT.20",
        ),
        serialization_alias="PRT.20",
        title="Participant Device Serial Number",
        description="O | Item #03480",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_21: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_21",
            "participant_device_donation_identification",
            "PRT.21",
        ),
        serialization_alias="PRT.21",
        title="Participant Device Donation Identification",
        description="O | Item #03481",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prt_22: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prt_22",
            "participation_device_type",
            "PRT.22",
        ),
        serialization_alias="PRT.22",
        title="Participation Device Type",
        description="C | Item #03483",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("prt_11", "prt_12", "prt_17", "prt_18", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
