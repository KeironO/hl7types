"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ARQ
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CNE import CNE
from ..datatypes.CWE import CWE
from ..datatypes.DR import DR
from ..datatypes.EI import EI
from ..datatypes.EIP import EIP
from ..datatypes.PL import PL
from ..datatypes.RI import RI
from ..datatypes.XAD import XAD
from ..datatypes.XCN import XCN
from ..datatypes.XTN import XTN

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class ARQ(HL7Segment):
    """Appointment Request (S10.6.1).

    Attributes
    ----------
    arq_1 : EI
        ARQ.1 - Placer Appointment ID (EI) R S10.6.1.1

    arq_2 : EI | None
        ARQ.2 - Filler Appointment ID (EI) C S10.6.1.2

    arq_3 : str | None
        ARQ.3 - Occurrence Number (NM) C S10.6.1.3

    arq_4 : EIP | None
        ARQ.4 - Placer Group Number (EIP) O S10.6.1.4

    arq_5 : CWE | None
        ARQ.5 - Schedule ID (CWE) O S10.6.1.5

    arq_6 : CWE | None
        ARQ.6 - Request Event Reason (CWE) O S10.6.1.6

    arq_7 : CWE | None
        ARQ.7 - Appointment Reason (CWE) O S10.6.1.7 | 0276 - Appointment reason codes

    arq_8 : CWE | None
        ARQ.8 - Appointment Type (CWE) O S10.6.1.8 | 0277 - Appointment Type Codes

    arq_9 : str | None
        ARQ.9 - Appointment Duration (NM) O S10.6.1.9

    arq_10 : CNE | None
        ARQ.10 - Appointment Duration Units (CNE) O S10.6.1.10

    arq_11 : list[DR] | None
        ARQ.11 - Requested Start Date/Time Range (DR) O rep S10.6.1.11

    arq_12 : str | None
        ARQ.12 - Priority-ARQ (ST) O S10.6.1.12

    arq_13 : RI | None
        ARQ.13 - Repeating Interval (RI) O S10.6.1.13

    arq_14 : str | None
        ARQ.14 - Repeating Interval Duration (ST) O S10.6.1.14

    arq_15 : list[XCN]
        ARQ.15 - Placer Contact Person (XCN) R rep S10.6.1.15

    arq_16 : list[XTN] | None
        ARQ.16 - Placer Contact Phone Number (XTN) O rep S10.6.1.16

    arq_17 : list[XAD] | None
        ARQ.17 - Placer Contact Address (XAD) O rep S10.6.1.17

    arq_18 : PL | None
        ARQ.18 - Placer Contact Location (PL) O S10.6.1.18

    arq_19 : list[XCN]
        ARQ.19 - Entered By Person (XCN) R rep S10.6.1.19

    arq_20 : list[XTN] | None
        ARQ.20 - Entered By Phone Number (XTN) O rep S10.6.1.20

    arq_21 : PL | None
        ARQ.21 - Entered By Location (PL) O S10.6.1.21

    arq_22 : EI | None
        ARQ.22 - Parent Placer Appointment ID (EI) O S10.6.1.22

    arq_23 : EI | None
        ARQ.23 - Parent Filler Appointment ID (EI) O S10.6.1.23

    arq_24 : list[EI] | None
        ARQ.24 - Placer Order Number (EI) C rep S10.6.1.24

    arq_25 : list[EI] | None
        ARQ.25 - Filler Order Number (EI) C rep S10.6.1.25
    """

    segment_id = 'ARQ'
    version = '2.8.2'

    arq_1: EI = Field(
        validation_alias=AliasChoices(
            "arq_1",
            "placer_appointment_id",
            "ARQ.1",
        ),
        serialization_alias="ARQ.1",
        title="Placer Appointment ID",
        description="R | Item #00860",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    arq_2: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_2",
            "filler_appointment_id",
            "ARQ.2",
        ),
        serialization_alias="ARQ.2",
        title="Filler Appointment ID",
        description="C | Item #00861",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_3",
            "occurrence_number",
            "ARQ.3",
        ),
        serialization_alias="ARQ.3",
        title="Occurrence Number",
        description="C | Item #00862",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_4: Optional[EIP] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_4",
            "placer_group_number",
            "ARQ.4",
        ),
        serialization_alias="ARQ.4",
        title="Placer Group Number",
        description="O | Item #00218",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'EIP', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_5: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_5",
            "schedule_id",
            "ARQ.5",
        ),
        serialization_alias="ARQ.5",
        title="Schedule ID",
        description="O | Item #00864",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_6: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_6",
            "request_event_reason",
            "ARQ.6",
        ),
        serialization_alias="ARQ.6",
        title="Request Event Reason",
        description="O | Item #00865",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_7: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_7",
            "appointment_reason",
            "ARQ.7",
        ),
        serialization_alias="ARQ.7",
        title="Appointment Reason",
        description="O | Item #00866 | Table 0276 - Appointment reason codes",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_8: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_8",
            "appointment_type",
            "ARQ.8",
        ),
        serialization_alias="ARQ.8",
        title="Appointment Type",
        description="O | Item #00867 | Table 0277 - Appointment Type Codes",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_9",
            "appointment_duration",
            "ARQ.9",
        ),
        serialization_alias="ARQ.9",
        title="Appointment Duration",
        description="O | Item #00868",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_10: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_10",
            "appointment_duration_units",
            "ARQ.10",
        ),
        serialization_alias="ARQ.10",
        title="Appointment Duration Units",
        description="O | Item #00869",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_11: Optional[List[DR]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_11",
            "requested_start_date_time_range",
            "ARQ.11",
        ),
        serialization_alias="ARQ.11",
        title="Requested Start Date/Time Range",
        description="O | Item #00870",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'DR', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    arq_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_12",
            "priority_arq",
            "ARQ.12",
        ),
        serialization_alias="ARQ.12",
        title="Priority-ARQ",
        description="O | Item #00871",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_13: Optional[RI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_13",
            "repeating_interval",
            "ARQ.13",
        ),
        serialization_alias="ARQ.13",
        title="Repeating Interval",
        description="O | Item #00872",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'RI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_14: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_14",
            "repeating_interval_duration",
            "ARQ.14",
        ),
        serialization_alias="ARQ.14",
        title="Repeating Interval Duration",
        description="O | Item #00873",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_15: List[XCN] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "arq_15",
            "placer_contact_person",
            "ARQ.15",
        ),
        serialization_alias="ARQ.15",
        title="Placer Contact Person",
        description="R | Item #00874",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'XCN', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    arq_16: Optional[List[XTN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_16",
            "placer_contact_phone_number",
            "ARQ.16",
        ),
        serialization_alias="ARQ.16",
        title="Placer Contact Phone Number",
        description="O | Item #00875",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'XTN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    arq_17: Optional[List[XAD]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_17",
            "placer_contact_address",
            "ARQ.17",
        ),
        serialization_alias="ARQ.17",
        title="Placer Contact Address",
        description="O | Item #00876",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    arq_18: Optional[PL] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_18",
            "placer_contact_location",
            "ARQ.18",
        ),
        serialization_alias="ARQ.18",
        title="Placer Contact Location",
        description="O | Item #00877",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'PL', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_19: List[XCN] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "arq_19",
            "entered_by_person",
            "ARQ.19",
        ),
        serialization_alias="ARQ.19",
        title="Entered By Person",
        description="R | Item #00878",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'XCN', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    arq_20: Optional[List[XTN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_20",
            "entered_by_phone_number",
            "ARQ.20",
        ),
        serialization_alias="ARQ.20",
        title="Entered By Phone Number",
        description="O | Item #00879",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'XTN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    arq_21: Optional[PL] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_21",
            "entered_by_location",
            "ARQ.21",
        ),
        serialization_alias="ARQ.21",
        title="Entered By Location",
        description="O | Item #00880",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'PL', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_22: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_22",
            "parent_placer_appointment_id",
            "ARQ.22",
        ),
        serialization_alias="ARQ.22",
        title="Parent Placer Appointment ID",
        description="O | Item #00881",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_23: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_23",
            "parent_filler_appointment_id",
            "ARQ.23",
        ),
        serialization_alias="ARQ.23",
        title="Parent Filler Appointment ID",
        description="O | Item #00882",
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    arq_24: Optional[List[EI]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_24",
            "placer_order_number",
            "ARQ.24",
        ),
        serialization_alias="ARQ.24",
        title="Placer Order Number",
        description="C | Item #00216",
        json_schema_extra={"hl7_position": 24, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    arq_25: Optional[List[EI]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "arq_25",
            "filler_order_number",
            "ARQ.25",
        ),
        serialization_alias="ARQ.25",
        title="Filler Order Number",
        description="C | Item #00217",
        json_schema_extra={"hl7_position": 25, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    @field_validator("arq_3", "arq_9", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
