"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: MFI
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.HD import HD

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class MFI(HL7Segment):
    """Master File Identification (S8.5.1).

    Attributes
    ----------
    mfi_1 : CWE
        MFI.1 - Master File Identifier (CWE) R S8.5.1.1 | 0175 - Master file identifier code

    mfi_2 : list[HD] | None
        MFI.2 - Master File Application Identifier (HD) O rep S8.5.1.2 | 0361 - Application

    mfi_3 : str
        MFI.3 - File-Level Event Code (ID) R S8.5.1.3 | 0178 - File level event code

    mfi_4 : str | None
        MFI.4 - Entered Date/Time (DTM) O S2.14.10.6

    mfi_5 : str | None
        MFI.5 - Effective Date/Time (DTM) O S8.5.1.5

    mfi_6 : str
        MFI.6 - Response Level Code (ID) R S8.5.1.6 | 0179 - Response level
    """

    segment_id = 'MFI'
    version = '2.6'

    mfi_1: CWE = Field(
        validation_alias=AliasChoices(
            "mfi_1",
            "master_file_identifier",
            "MFI.1",
        ),
        serialization_alias="MFI.1",
        title="Master File Identifier",
        description=(
            "R | Item #00658 | Table 0175 - Master file identifier code"
        ),
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    mfi_2: Optional[List[HD]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mfi_2",
            "master_file_application_identifier",
            "MFI.2",
        ),
        serialization_alias="MFI.2",
        title="Master File Application Identifier",
        description="O | Item #00659 | Table 0361 - Application",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    mfi_3: str = Field(
        validation_alias=AliasChoices(
            "mfi_3",
            "file_level_event_code",
            "MFI.3",
        ),
        serialization_alias="MFI.3",
        title="File-Level Event Code",
        description=(
            "R | Item #00660 | Table 0178 - File level event code | LEN:3"
        ),
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    mfi_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mfi_4",
            "entered_date_time",
            "MFI.4",
        ),
        serialization_alias="MFI.4",
        title="Entered Date/Time",
        description="O | Item #00661 | LEN:24",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mfi_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mfi_5",
            "effective_date_time",
            "MFI.5",
        ),
        serialization_alias="MFI.5",
        title="Effective Date/Time",
        description="O | Item #00662 | LEN:24",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mfi_6: str = Field(
        validation_alias=AliasChoices(
            "mfi_6",
            "response_level_code",
            "MFI.6",
        ),
        serialization_alias="MFI.6",
        title="Response Level Code",
        description="R | Item #00663 | Table 0179 - Response level | LEN:2",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    @field_validator("mfi_4", "mfi_5", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
