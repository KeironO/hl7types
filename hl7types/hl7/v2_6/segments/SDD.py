"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: SDD
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.EI import EI

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class SDD(HL7Segment):
    """Sterilization Device Data (S17.7.3).

    Attributes
    ----------
    sdd_1 : EI | None
        SDD.1 - Lot Number (EI) O S17.7.3.1

    sdd_2 : EI | None
        SDD.2 - Device Number (EI) O S17.7.3.2

    sdd_3 : str | None
        SDD.3 - Device Name (ST) O S17.7.3.3

    sdd_4 : str | None
        SDD.4 - Device Data State (IS) O S17.7.3.4 | 0667 - Device Data State

    sdd_5 : str | None
        SDD.5 - Load Status (IS) O S17.7.3.5 | 0669 - Load Status

    sdd_6 : str | None
        SDD.6 - Control Code (NM) O S17.7.3.6

    sdd_7 : str | None
        SDD.7 - Operator Name (ST) O S17.7.3.7
    """

    segment_id = 'SDD'
    version = '2.6'

    sdd_1: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sdd_1",
            "lot_number",
            "SDD.1",
        ),
        serialization_alias="SDD.1",
        title="Lot Number",
        description="O | Item #02098",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sdd_2: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sdd_2",
            "device_number",
            "SDD.2",
        ),
        serialization_alias="SDD.2",
        title="Device Number",
        description="O | Item #02099",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sdd_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sdd_3",
            "device_name",
            "SDD.3",
        ),
        serialization_alias="SDD.3",
        title="Device Name",
        description="O | Item #02281 | LEN:999",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sdd_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sdd_4",
            "device_data_state",
            "SDD.4",
        ),
        serialization_alias="SDD.4",
        title="Device Data State",
        description="O | Item #02100 | Table 0667 - Device Data State | LEN:1",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sdd_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sdd_5",
            "load_status",
            "SDD.5",
        ),
        serialization_alias="SDD.5",
        title="Load Status",
        description="O | Item #02101 | Table 0669 - Load Status | LEN:3",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sdd_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sdd_6",
            "control_code",
            "SDD.6",
        ),
        serialization_alias="SDD.6",
        title="Control Code",
        description="O | Item #02102 | LEN:3",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sdd_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sdd_7",
            "operator_name",
            "SDD.7",
        ),
        serialization_alias="SDD.7",
        title="Operator Name",
        description="O | Item #02103 | LEN:15",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("sdd_6", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
