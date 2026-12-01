"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RQD
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE

_RE_SI = re.compile(r'\d*')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')
_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class RQD(HL7Segment):
    """RQD - requisition detail segment (S4.7.1).

    Attributes
    ----------
    rqd_1 : str | None
        RQD.1 - Requisition Line Number (SI) O S4.7.1.1

    rqd_2 : CE | None
        RQD.2 - Item Code - Internal (CE) C S4.7.1.2

    rqd_3 : CE | None
        RQD.3 - Item Code - External (CE) C S4.7.1.3

    rqd_4 : CE | None
        RQD.4 - Hospital Item Code (CE) C S4.7.1.4

    rqd_5 : str | None
        RQD.5 - Requisition Quantity (NM) O S4.7.1.5

    rqd_6 : CE | None
        RQD.6 - Requisition Unit of Measure (CE) O S4.7.1.6

    rqd_7 : str | None
        RQD.7 - Dept. Cost Center (IS) O S4.7.1.7 | 0319 - Department Cost Center

    rqd_8 : str | None
        RQD.8 - Item Natural Account Code (IS) O S4.7.1.8 | 0320 - Item Natural Account Code

    rqd_9 : CE | None
        RQD.9 - Deliver To ID (CE) O S4.7.1.9

    rqd_10 : str | None
        RQD.10 - Date Needed (DT) O S4.7.1.10
    """

    segment_id = 'RQD'
    version = '2.3.1'

    rqd_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_1",
            "requisition_line_number",
            "RQD.1",
        ),
        serialization_alias="RQD.1",
        title="Requisition Line Number",
        description="O | Item #00275 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_2",
            "item_code_internal",
            "RQD.2",
        ),
        serialization_alias="RQD.2",
        title="Item Code - Internal",
        description="C | Item #00276",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_3",
            "item_code_external",
            "RQD.3",
        ),
        serialization_alias="RQD.3",
        title="Item Code - External",
        description="C | Item #00277",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_4",
            "hospital_item_code",
            "RQD.4",
        ),
        serialization_alias="RQD.4",
        title="Hospital Item Code",
        description="C | Item #00278",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_5",
            "requisition_quantity",
            "RQD.5",
        ),
        serialization_alias="RQD.5",
        title="Requisition Quantity",
        description="O | Item #00279 | LEN:6",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_6",
            "requisition_unit_of_measure",
            "RQD.6",
        ),
        serialization_alias="RQD.6",
        title="Requisition Unit of Measure",
        description="O | Item #00280",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_7",
            "dept_cost_center",
            "RQD.7",
        ),
        serialization_alias="RQD.7",
        title="Dept. Cost Center",
        description=(
            "O | Item #00281 | Table 0319 - Department Cost Center | LEN:30"
        ),
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_8",
            "item_natural_account_code",
            "RQD.8",
        ),
        serialization_alias="RQD.8",
        title="Item Natural Account Code",
        description=(
            "O | Item #00282 | Table 0320 - Item Natural Account Code | LEN:30"
        ),
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_9: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_9",
            "deliver_to_id",
            "RQD.9",
        ),
        serialization_alias="RQD.9",
        title="Deliver To ID",
        description="O | Item #00283",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rqd_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rqd_10",
            "date_needed",
            "RQD.10",
        ),
        serialization_alias="RQD.10",
        title="Date Needed",
        description="O | Item #00284 | LEN:8",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("rqd_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    @field_validator("rqd_5", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    @field_validator("rqd_10", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
