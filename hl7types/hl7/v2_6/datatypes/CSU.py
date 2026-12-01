"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: CSU
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CSU(HL7Composite):
    """Channel sensitivity and units (S2.A.12).

    Attributes
    ----------
    csu_1 : str
        CSU.1 (req) - Channel Sensitivity (NM)

    csu_2 : str | None
        CSU.2 (opt) - Unit of Measure Identifier (ST)

    csu_3 : str | None
        CSU.3 (opt) - Unit of Measure Description (ST)

    csu_4 : str | None
        CSU.4 (opt) - Unit of Measure Coding System (ID)

    csu_5 : str | None
        CSU.5 (opt) - Alternate Unit of Measure Identifier (ST)

    csu_6 : str | None
        CSU.6 (opt) - Alternate Unit of Measure Description (ST)

    csu_7 : str | None
        CSU.7 (opt) - Alternate Unit of Measure Coding System (ID)
    """

    datatype_id = 'CSU'
    version = '2.6'

    csu_1: str = Field(
        max_length=60,
        validation_alias=AliasChoices(
            "csu_1",
            "channel_sensitivity",
            "CSU.1",
        ),
        serialization_alias="CSU.1",
        title="Channel Sensitivity",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    csu_2: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "csu_2",
            "unit_of_measure_identifier",
            "CSU.2",
        ),
        serialization_alias="CSU.2",
        title="Unit of Measure Identifier",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    csu_3: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "csu_3",
            "unit_of_measure_description",
            "CSU.3",
        ),
        serialization_alias="CSU.3",
        title="Unit of Measure Description",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    csu_4: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "csu_4",
            "unit_of_measure_coding_system",
            "CSU.4",
        ),
        serialization_alias="CSU.4",
        title="Unit of Measure Coding System",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    csu_5: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "csu_5",
            "alternate_unit_of_measure_identifier",
            "CSU.5",
        ),
        serialization_alias="CSU.5",
        title="Alternate Unit of Measure Identifier",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    csu_6: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "csu_6",
            "alternate_unit_of_measure_description",
            "CSU.6",
        ),
        serialization_alias="CSU.6",
        title="Alternate Unit of Measure Description",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    csu_7: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "csu_7",
            "alternate_unit_of_measure_coding_system",
            "CSU.7",
        ),
        serialization_alias="CSU.7",
        title="Alternate Unit of Measure Coding System",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("csu_1", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
