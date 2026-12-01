"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8
Class: CDO
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CQ import CQ

_RE_SI = re.compile(r'\d*')


class CDO(HL7Segment):
    """Cumulative Dosage (S4.A.9).

    Attributes
    ----------
    cdo_1 : str | None
        CDO.1 - Set ID - CDO (SI) O S4.A.9.1

    cdo_2 : str | None
        CDO.2 - Action Code (ID) O S4.A.8.22 | 0206 - Segment Action Code

    cdo_3 : CQ | None
        CDO.3 - Cumulative Dosage Limit (CQ) O S4.A.9.3

    cdo_4 : CQ | None
        CDO.4 - Cumulative Dosage Limit Time Interval (CQ) O S4.A.9.4 | 0924 - Cumulative Dosage Limit UoM
    """

    segment_id = 'CDO'
    version = '2.8'

    cdo_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cdo_1",
            "set_id_cdo",
            "CDO.1",
        ),
        serialization_alias="CDO.1",
        title="Set ID - CDO",
        description="O | Item #03430 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cdo_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cdo_2",
            "action_code",
            "CDO.2",
        ),
        serialization_alias="CDO.2",
        title="Action Code",
        description=(
            "O | Item #00816 | Table 0206 - Segment Action Code | LEN:2"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cdo_3: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cdo_3",
            "cumulative_dosage_limit",
            "CDO.3",
        ),
        serialization_alias="CDO.3",
        title="Cumulative Dosage Limit",
        description="O | Item #03397",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cdo_4: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cdo_4",
            "cumulative_dosage_limit_time_interval",
            "CDO.4",
        ),
        serialization_alias="CDO.4",
        title="Cumulative Dosage Limit Time Interval",
        description=(
            "O | Item #03398 | Table 0924 - Cumulative Dosage Limit UoM"
        ),
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cdo_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    model_config = ConfigDict(populate_by_name=True)
