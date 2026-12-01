"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RCD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class RCD(HL7Composite):
    """Row column definition (S2.A.61).

    Attributes
    ----------
    rcd_1 : str | None
        RCD.1 (opt) - Segment Field Name (ST)

    rcd_2 : str | None
        RCD.2 (opt) - HL7 Data Type (ID)

    rcd_3 : str | None
        RCD.3 (opt) - Maximum Column Width (NM)
    """

    datatype_id = 'RCD'
    version = '2.7.1'

    rcd_1: Optional[str] = Field(
        default=None,
        max_length=12,
        validation_alias=AliasChoices(
            "rcd_1",
            "segment_field_name",
            "RCD.1",
        ),
        serialization_alias="RCD.1",
        title="Segment Field Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rcd_2: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "rcd_2",
            "hl7_data_type",
            "RCD.2",
        ),
        serialization_alias="RCD.2",
        title="HL7 Data Type",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rcd_3: Optional[str] = Field(
        default=None,
        max_length=5,
        validation_alias=AliasChoices(
            "rcd_3",
            "maximum_column_width",
            "RCD.3",
        ),
        serialization_alias="RCD.3",
        title="Maximum Column Width",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("rcd_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
