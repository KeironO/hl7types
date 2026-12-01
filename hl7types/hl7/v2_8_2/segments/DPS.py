"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: DPS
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

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class DPS(HL7Segment):
    """Diagnosis and Procedure Code (S8.8.19).

    Attributes
    ----------
    dps_1 : CWE
        DPS.1 - Diagnosis Code - MCP (CWE) R S8.8.19.1 | 0051 - Diagnosis Code

    dps_2 : list[CWE]
        DPS.2 - Procedure Code (CWE) R rep S8.8.19.2 | 0941 - Procedure Code

    dps_3 : str | None
        DPS.3 - Effective Date/Time (DTM) O S8.5.1.5

    dps_4 : str | None
        DPS.4 - Expiration Date/Time (DTM) O S8.8.19.4

    dps_5 : CNE | None
        DPS.5 - Type of Limitation (CNE) O S8.8.19.5 | 0940 - Limitation Type Codes
    """

    segment_id = 'DPS'
    version = '2.8.2'

    dps_1: CWE = Field(
        validation_alias=AliasChoices(
            "dps_1",
            "diagnosis_code_mcp",
            "DPS.1",
        ),
        serialization_alias="DPS.1",
        title="Diagnosis Code - MCP",
        description="R | Item #03472 | Table 0051 - Diagnosis Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    dps_2: List[CWE] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "dps_2",
            "procedure_code",
            "DPS.2",
        ),
        serialization_alias="DPS.2",
        title="Procedure Code",
        description="R | Item #03484 | Table 0941 - Procedure Code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    dps_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dps_3",
            "effective_date_time",
            "DPS.3",
        ),
        serialization_alias="DPS.3",
        title="Effective Date/Time",
        description="O | Item #00662",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dps_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dps_4",
            "expiration_date_time",
            "DPS.4",
        ),
        serialization_alias="DPS.4",
        title="Expiration Date/Time",
        description="O | Item #03473",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dps_5: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dps_5",
            "type_of_limitation",
            "DPS.5",
        ),
        serialization_alias="DPS.5",
        title="Type of Limitation",
        description="O | Item #03474 | Table 0940 - Limitation Type Codes",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dps_3", "dps_4", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
