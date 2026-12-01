"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: ERL
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class ERL(HL7Composite):
    """Error location (S2.A.28).

    Attributes
    ----------
    erl_1 : str
        ERL.1 (req) - Segment ID (ST)

    erl_2 : str
        ERL.2 (req) - Segment Sequence (NM)

    erl_3 : str | None
        ERL.3 (opt) - Field Position (NM)

    erl_4 : str | None
        ERL.4 (opt) - Field Repetition (NM)

    erl_5 : str | None
        ERL.5 (opt) - Component Number (NM)

    erl_6 : str | None
        ERL.6 (opt) - Sub-Component Number (NM)
    """

    datatype_id = 'ERL'
    version = '2.6'

    erl_1: str = Field(
        max_length=3,
        validation_alias=AliasChoices(
            "erl_1",
            "segment_id",
            "ERL.1",
        ),
        serialization_alias="ERL.1",
        title="Segment ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    erl_2: str = Field(
        max_length=2,
        validation_alias=AliasChoices(
            "erl_2",
            "segment_sequence",
            "ERL.2",
        ),
        serialization_alias="ERL.2",
        title="Segment Sequence",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    erl_3: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "erl_3",
            "field_position",
            "ERL.3",
        ),
        serialization_alias="ERL.3",
        title="Field Position",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    erl_4: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "erl_4",
            "field_repetition",
            "ERL.4",
        ),
        serialization_alias="ERL.4",
        title="Field Repetition",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    erl_5: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "erl_5",
            "component_number",
            "ERL.5",
        ),
        serialization_alias="ERL.5",
        title="Component Number",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    erl_6: Optional[str] = Field(
        default=None,
        max_length=2,
        validation_alias=AliasChoices(
            "erl_6",
            "sub_component_number",
            "ERL.6",
        ),
        serialization_alias="ERL.6",
        title="Sub-Component Number",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("erl_2", "erl_3", "erl_4", "erl_5", "erl_6", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
