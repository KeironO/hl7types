"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CM_FINANCE
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class CM_FINANCE(HL7Composite):
    """Cm für finanzen.

    Attributes
    ----------
    cm_finance_1 : str | None
        CM_FINANCE.1 (opt) - financial class ID (ID)

    cm_finance_2 : TS | None
        CM_FINANCE.2 (opt) - effective date (TS)
    """

    datatype_id = 'CM_FINANCE'
    version = '2.2'

    cm_finance_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_finance_1",
            "financial_class_id",
            "CM_FINANCE.1",
        ),
        serialization_alias="CM_FINANCE.1",
        title="financial class ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_finance_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_finance_2",
            "effective_date",
            "CM_FINANCE.2",
        ),
        serialization_alias="CM_FINANCE.2",
        title="effective date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
