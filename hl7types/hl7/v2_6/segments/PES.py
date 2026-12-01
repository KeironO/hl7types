"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: PES
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.EI import EI
from ..datatypes.XAD import XAD
from ..datatypes.XCN import XCN
from ..datatypes.XON import XON
from ..datatypes.XTN import XTN

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')
_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class PES(HL7Segment):
    """Product Experience Sender (S7.12.1).

    Attributes
    ----------
    pes_1 : list[XON] | None
        PES.1 - Sender Organization Name (XON) O rep S7.12.1.1

    pes_2 : list[XCN] | None
        PES.2 - Sender Individual Name (XCN) O rep S7.12.1.2

    pes_3 : list[XAD] | None
        PES.3 - Sender Address (XAD) O rep S7.12.1.3

    pes_4 : list[XTN] | None
        PES.4 - Sender Telephone (XTN) O rep S7.12.1.4

    pes_5 : EI | None
        PES.5 - Sender Event Identifier (EI) O S7.12.1.5

    pes_6 : str | None
        PES.6 - Sender Sequence Number (NM) O S7.12.1.6

    pes_7 : list[str] | None
        PES.7 - Sender Event Description (FT) O rep S7.12.1.7

    pes_8 : str | None
        PES.8 - Sender Comment (FT) O S7.12.1.8

    pes_9 : str | None
        PES.9 - Sender Aware Date/Time (DTM) O S7.12.1.9

    pes_10 : str
        PES.10 - Event Report Date (DTM) R S7.12.1.10

    pes_11 : list[str] | None
        PES.11 - Event Report Timing/Type (ID) O rep S7.12.1.11 | 0234 - Report timing

    pes_12 : str | None
        PES.12 - Event Report Source (ID) O S7.12.1.12 | 0235 - Report source

    pes_13 : list[str] | None
        PES.13 - Event Reported To (ID) O rep S7.12.1.13 | 0236 - Event Reported To
    """

    segment_id = 'PES'
    version = '2.6'

    pes_1: Optional[List[XON]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_1",
            "sender_organization_name",
            "PES.1",
        ),
        serialization_alias="PES.1",
        title="Sender Organization Name",
        description="O | Item #01059",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'XON', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pes_2: Optional[List[XCN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_2",
            "sender_individual_name",
            "PES.2",
        ),
        serialization_alias="PES.2",
        title="Sender Individual Name",
        description="O | Item #01060",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pes_3: Optional[List[XAD]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_3",
            "sender_address",
            "PES.3",
        ),
        serialization_alias="PES.3",
        title="Sender Address",
        description="O | Item #01062",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pes_4: Optional[List[XTN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_4",
            "sender_telephone",
            "PES.4",
        ),
        serialization_alias="PES.4",
        title="Sender Telephone",
        description="O | Item #01063",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'XTN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pes_5: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_5",
            "sender_event_identifier",
            "PES.5",
        ),
        serialization_alias="PES.5",
        title="Sender Event Identifier",
        description="O | Item #01064",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pes_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_6",
            "sender_sequence_number",
            "PES.6",
        ),
        serialization_alias="PES.6",
        title="Sender Sequence Number",
        description="O | Item #01065 | LEN:16",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pes_7: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_7",
            "sender_event_description",
            "PES.7",
        ),
        serialization_alias="PES.7",
        title="Sender Event Description",
        description="O | Item #01066",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pes_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_8",
            "sender_comment",
            "PES.8",
        ),
        serialization_alias="PES.8",
        title="Sender Comment",
        description="O | Item #01067",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pes_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_9",
            "sender_aware_date_time",
            "PES.9",
        ),
        serialization_alias="PES.9",
        title="Sender Aware Date/Time",
        description="O | Item #01068 | LEN:24",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pes_10: str = Field(
        validation_alias=AliasChoices(
            "pes_10",
            "event_report_date",
            "PES.10",
        ),
        serialization_alias="PES.10",
        title="Event Report Date",
        description="R | Item #01069 | LEN:24",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'DTM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pes_11: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_11",
            "event_report_timing_type",
            "PES.11",
        ),
        serialization_alias="PES.11",
        title="Event Report Timing/Type",
        description="O | Item #01070 | Table 0234 - Report timing | LEN:3",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 2},
    )

    pes_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_12",
            "event_report_source",
            "PES.12",
        ),
        serialization_alias="PES.12",
        title="Event Report Source",
        description="O | Item #01071 | Table 0235 - Report source | LEN:1",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pes_13: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pes_13",
            "event_reported_to",
            "PES.13",
        ),
        serialization_alias="PES.13",
        title="Event Reported To",
        description="O | Item #01072 | Table 0236 - Event Reported To | LEN:1",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    @field_validator("pes_6", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    @field_validator("pes_9", "pes_10", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
