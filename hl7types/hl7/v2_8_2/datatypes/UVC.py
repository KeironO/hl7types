"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: UVC
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CWE import CWE
from .MO import MO

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class UVC(HL7Composite):
    """Ub value code and amount (S2.A.81).

    Attributes
    ----------
    uvc_1 : CWE
        UVC.1 (req) - Value Code (CWE)

    uvc_2 : MO | None
        UVC.2 (opt) - Value Amount (MO)

    uvc_3 : str | None
        UVC.3 (opt) - Non-Monetary Value Amount / Quantity (NM)

    uvc_4 : CWE | None
        UVC.4 (opt) - Non-Monetary Value Amount / Units (CWE)
    """

    datatype_id = 'UVC'
    version = '2.8.2'

    uvc_1: CWE = Field(
        validation_alias=AliasChoices(
            "uvc_1",
            "value_code",
            "UVC.1",
        ),
        serialization_alias="UVC.1",
        title="Value Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    uvc_2: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "uvc_2",
            "value_amount",
            "UVC.2",
        ),
        serialization_alias="UVC.2",
        title="Value Amount",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    uvc_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "uvc_3",
            "non_monetary_value_amount_quantity",
            "UVC.3",
        ),
        serialization_alias="UVC.3",
        title="Non-Monetary Value Amount / Quantity",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    uvc_4: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "uvc_4",
            "non_monetary_value_amount_units",
            "UVC.4",
        ),
        serialization_alias="UVC.4",
        title="Non-Monetary Value Amount / Units",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("uvc_3", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
