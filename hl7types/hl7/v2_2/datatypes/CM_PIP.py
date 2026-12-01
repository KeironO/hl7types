"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_PIP
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CE import CE

_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class CM_PIP(HL7Composite):
    """Privileges.

    Attributes
    ----------
    cm_pip_1 : CE | None
        CM_PIP.1 (opt) - Privilege (CE)

    cm_pip_2 : CE | None
        CM_PIP.2 (opt) - privilege class (CE)

    cm_pip_3 : str | None
        CM_PIP.3 (opt) - expiration date (DT)

    cm_pip_4 : str | None
        CM_PIP.4 (opt) - activation date (DT)
    """

    datatype_id = 'CM_PIP'
    version = '2.2'

    cm_pip_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pip_1",
            "privilege",
            "CM_PIP.1",
        ),
        serialization_alias="CM_PIP.1",
        title="Privilege",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pip_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pip_2",
            "privilege_class",
            "CM_PIP.2",
        ),
        serialization_alias="CM_PIP.2",
        title="privilege class",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pip_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pip_3",
            "expiration_date",
            "CM_PIP.3",
        ),
        serialization_alias="CM_PIP.3",
        title="expiration date",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_pip_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_pip_4",
            "activation_date",
            "CM_PIP.4",
        ),
        serialization_alias="CM_PIP.4",
        title="activation date",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cm_pip_3", "cm_pip_4", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
