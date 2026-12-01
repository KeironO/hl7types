"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: TQ
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Composite

from .CQ import CQ
from .CWE import CWE
from .OSD import OSD
from .RI import RI

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class TQ(HL7Composite):
    """Timing quantity (S2.A.76).

    Attributes
    ----------
    tq_1 : CQ | None
        TQ.1 (opt) - Quantity (CQ)

    tq_2 : RI | None
        TQ.2 (opt) - Interval (RI)

    tq_3 : str | None
        TQ.3 (opt) - Duration (ST)

    tq_4 : str | None
        TQ.4 (opt) - Start Date/Time (DTM)

    tq_5 : str | None
        TQ.5 (opt) - End Date/Time (DTM)

    tq_6 : str | None
        TQ.6 (opt) - Priority (ST)

    tq_7 : str | None
        TQ.7 (opt) - Condition (ST)

    tq_8 : str | None
        TQ.8 (opt) - Text (TX)

    tq_9 : str | None
        TQ.9 (opt) - Conjunction (ID)

    tq_10 : OSD | None
        TQ.10 (opt) - Order Sequencing (OSD)

    tq_11 : CWE | None
        TQ.11 (opt) - Occurrence Duration (CWE)

    tq_12 : str | None
        TQ.12 (opt) - Total Occurrences (NM)
    """

    datatype_id = 'TQ'
    version = '2.6'

    tq_1: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tq_1",
            "quantity",
            "TQ.1",
        ),
        serialization_alias="TQ.1",
        title="Quantity",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_2: Optional[RI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tq_2",
            "interval",
            "TQ.2",
        ),
        serialization_alias="TQ.2",
        title="Interval",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'RI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_3: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "tq_3",
            "duration",
            "TQ.3",
        ),
        serialization_alias="TQ.3",
        title="Duration",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_4: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "tq_4",
            "start_date_time",
            "TQ.4",
        ),
        serialization_alias="TQ.4",
        title="Start Date/Time",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_5: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "tq_5",
            "end_date_time",
            "TQ.5",
        ),
        serialization_alias="TQ.5",
        title="End Date/Time",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_6: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "tq_6",
            "priority",
            "TQ.6",
        ),
        serialization_alias="TQ.6",
        title="Priority",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_7: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "tq_7",
            "condition",
            "TQ.7",
        ),
        serialization_alias="TQ.7",
        title="Condition",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tq_8",
            "text",
            "TQ.8",
        ),
        serialization_alias="TQ.8",
        title="Text",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_9: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "tq_9",
            "conjunction",
            "TQ.9",
        ),
        serialization_alias="TQ.9",
        title="Conjunction",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_10: Optional[OSD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tq_10",
            "order_sequencing",
            "TQ.10",
        ),
        serialization_alias="TQ.10",
        title="Order Sequencing",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'OSD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_11: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tq_11",
            "occurrence_duration",
            "TQ.11",
        ),
        serialization_alias="TQ.11",
        title="Occurrence Duration",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tq_12: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "tq_12",
            "total_occurrences",
            "TQ.12",
        ),
        serialization_alias="TQ.12",
        title="Total Occurrences",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("tq_4", "tq_5", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    @field_validator("tq_12", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
