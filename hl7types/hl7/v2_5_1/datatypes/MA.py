"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MA
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class MA(HL7Composite):
    """Multiplexed array (S2.A.1.40).

    Attributes
    ----------
    ma_1 : str | None
        MA.1 (opt) - Sample 1 From Channel 1 (NM)

    ma_2 : str | None
        MA.2 (opt) - Sample 1 From Channel 2 (NM)

    ma_3 : str | None
        MA.3 (opt) - Sample 1 From Channel N (NM)

    ma_4 : str | None
        MA.4 (opt) - Sample 2 From Channel 1 (NM)

    ma_5 : str | None
        MA.5 (opt) - Sample 2 From Channel N (NM)

    ma_6 : str | None
        MA.6 (opt) - Sample N From Channel N (NM)
    """

    datatype_id = 'MA'
    version = '2.5.1'

    ma_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ma_1",
            "sample_1_from_channel_1",
            "MA.1",
        ),
        serialization_alias="MA.1",
        title="Sample 1 From Channel 1",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ma_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ma_2",
            "sample_1_from_channel_2",
            "MA.2",
        ),
        serialization_alias="MA.2",
        title="Sample 1 From Channel 2",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ma_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ma_3",
            "sample_1_from_channel_n",
            "MA.3",
        ),
        serialization_alias="MA.3",
        title="Sample 1 From Channel N",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ma_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ma_4",
            "sample_2_from_channel_1",
            "MA.4",
        ),
        serialization_alias="MA.4",
        title="Sample 2 From Channel 1",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ma_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ma_5",
            "sample_2_from_channel_n",
            "MA.5",
        ),
        serialization_alias="MA.5",
        title="Sample 2 From Channel N",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ma_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ma_6",
            "sample_n_from_channel_n",
            "MA.6",
        ),
        serialization_alias="MA.6",
        title="Sample N From Channel N",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("ma_1", "ma_2", "ma_3", "ma_4", "ma_5", "ma_6", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
