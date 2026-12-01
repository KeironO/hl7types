"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: CM1
Type: Segment
"""
from __future__ import annotations

import re

from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE

_RE_SI = re.compile(r'\d*')


class CM1(HL7Segment):
    """CM1 - clinical study phase master segment (S8.10.3).

    Attributes
    ----------
    cm1_1 : str
        CM1.1 - Set ID - CM1 (SI) R S8.10.3.1

    cm1_2 : CE
        CM1.2 - Study Phase Identifier (CE) R S8.10.3.2

    cm1_3 : str
        CM1.3 - Description of Study Phase (ST) R S8.10.3.3
    """

    segment_id = 'CM1'
    version = '2.3.1'

    cm1_1: str = Field(
        validation_alias=AliasChoices(
            "cm1_1",
            "set_id_cm1",
            "CM1.1",
        ),
        serialization_alias="CM1.1",
        title="Set ID - CM1",
        description="R | Item #01021 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    cm1_2: CE = Field(
        validation_alias=AliasChoices(
            "cm1_2",
            "study_phase_identifier",
            "CM1.2",
        ),
        serialization_alias="CM1.2",
        title="Study Phase Identifier",
        description="R | Item #01022",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    cm1_3: str = Field(
        validation_alias=AliasChoices(
            "cm1_3",
            "description_of_study_phase",
            "CM1.3",
        ),
        serialization_alias="CM1.3",
        title="Description of Study Phase",
        description="R | Item #01023 | LEN:300",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    @field_validator("cm1_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    model_config = ConfigDict(populate_by_name=True)
