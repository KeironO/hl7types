"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OG
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class OG(HL7Composite):
    """Observation grouper (S2.A.50).

    Attributes
    ----------
    og_1 : str | None
        OG.1 (opt) - Original Sub-Identifier (ST)

    og_2 : str | None
        OG.2 (opt) - Group (NM)

    og_3 : str | None
        OG.3 (opt) - Sequence (NM)

    og_4 : str | None
        OG.4 (opt) - Identifier (ST)
    """

    datatype_id = 'OG'
    version = '2.8.2'

    og_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "og_1",
            "original_sub_identifier",
            "OG.1",
        ),
        serialization_alias="OG.1",
        title="Original Sub-Identifier",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    og_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "og_2",
            "group",
            "OG.2",
        ),
        serialization_alias="OG.2",
        title="Group",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    og_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "og_3",
            "sequence",
            "OG.3",
        ),
        serialization_alias="OG.3",
        title="Sequence",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    og_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "og_4",
            "identifier",
            "OG.4",
        ),
        serialization_alias="OG.4",
        title="Identifier",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("og_2", "og_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
