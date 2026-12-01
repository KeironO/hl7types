"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: ROL
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.EI import EI
from ..datatypes.PL import PL
from ..datatypes.XAD import XAD
from ..datatypes.XCN import XCN
from ..datatypes.XON import XON
from ..datatypes.XTN import XTN

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class ROL(HL7Segment):
    """Role (S15.4.7).

    Attributes
    ----------
    rol_1 : EI | None
        ROL.1 - Role Instance ID (EI) C S15.4.7.1

    rol_2 : str
        ROL.2 - Action Code (ID) R S12.4.1.1 | 0287 - Problem/Goal Action Code

    rol_3 : CWE
        ROL.3 - Role-ROL (CWE) R S15.4.7.3 | 0443 - Provider Role

    rol_4 : list[XCN]
        ROL.4 - Role Person (XCN) R rep S15.4.7.4

    rol_5 : str | None
        ROL.5 - Role Begin Date/Time (DTM) O S15.4.7.5

    rol_6 : str | None
        ROL.6 - Role End Date/Time (DTM) O S15.4.7.6

    rol_7 : CWE | None
        ROL.7 - Role Duration (CWE) O S15.4.7.7

    rol_8 : CWE | None
        ROL.8 - Role Action Reason (CWE) O S15.4.7.8

    rol_9 : list[CWE] | None
        ROL.9 - Provider Type (CWE) O rep S15.4.7.9

    rol_10 : CWE | None
        ROL.10 - Organization Unit Type (CWE) O S15.4.7.10 | 0406 - Organization Unit Type

    rol_11 : list[XAD] | None
        ROL.11 - Office/Home Address/Birthplace (XAD) O rep S15.4.7.11

    rol_12 : list[XTN] | None
        ROL.12 - Phone (XTN) O rep S15.4.7.12

    rol_13 : PL | None
        ROL.13 - Person's Location (PL) O S15.4.7.13

    rol_14 : XON | None
        ROL.14 - Organization (XON) O S15.4.7.14
    """

    segment_id = 'ROL'
    version = '2.7.1'

    rol_1: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_1",
            "role_instance_id",
            "ROL.1",
        ),
        serialization_alias="ROL.1",
        title="Role Instance ID",
        description="C | Item #01206",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rol_2: str = Field(
        validation_alias=AliasChoices(
            "rol_2",
            "action_code",
            "ROL.2",
        ),
        serialization_alias="ROL.2",
        title="Action Code",
        description=(
            "R | Item #00816 | Table 0287 - Problem/Goal Action Code | LEN:2"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rol_3: CWE = Field(
        validation_alias=AliasChoices(
            "rol_3",
            "role_rol",
            "ROL.3",
        ),
        serialization_alias="ROL.3",
        title="Role-ROL",
        description="R | Item #01197 | Table 0443 - Provider Role",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rol_4: List[XCN] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "rol_4",
            "role_person",
            "ROL.4",
        ),
        serialization_alias="ROL.4",
        title="Role Person",
        description="R | Item #01198",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'XCN', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    rol_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_5",
            "role_begin_date_time",
            "ROL.5",
        ),
        serialization_alias="ROL.5",
        title="Role Begin Date/Time",
        description="O | Item #01199",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rol_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_6",
            "role_end_date_time",
            "ROL.6",
        ),
        serialization_alias="ROL.6",
        title="Role End Date/Time",
        description="O | Item #01200",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rol_7: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_7",
            "role_duration",
            "ROL.7",
        ),
        serialization_alias="ROL.7",
        title="Role Duration",
        description="O | Item #01201",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rol_8: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_8",
            "role_action_reason",
            "ROL.8",
        ),
        serialization_alias="ROL.8",
        title="Role Action Reason",
        description="O | Item #01205",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rol_9: Optional[List[CWE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_9",
            "provider_type",
            "ROL.9",
        ),
        serialization_alias="ROL.9",
        title="Provider Type",
        description="O | Item #01510",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rol_10: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_10",
            "organization_unit_type",
            "ROL.10",
        ),
        serialization_alias="ROL.10",
        title="Organization Unit Type",
        description="O | Item #01461 | Table 0406 - Organization Unit Type",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rol_11: Optional[List[XAD]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_11",
            "office_home_address_birthplace",
            "ROL.11",
        ),
        serialization_alias="ROL.11",
        title="Office/Home Address/Birthplace",
        description="O | Item #00679",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rol_12: Optional[List[XTN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_12",
            "phone",
            "ROL.12",
        ),
        serialization_alias="ROL.12",
        title="Phone",
        description="O | Item #00678",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'XTN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rol_13: Optional[PL] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_13",
            "person_s_location",
            "ROL.13",
        ),
        serialization_alias="ROL.13",
        title="Person's Location",
        description="O | Item #02183",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'PL', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rol_14: Optional[XON] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rol_14",
            "organization",
            "ROL.14",
        ),
        serialization_alias="ROL.14",
        title="Organization",
        description="O | Item #02377",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'XON', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("rol_5", "rol_6", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
