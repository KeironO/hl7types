"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: FC
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class FC(HL7Composite):
    """Financial class (S2.A.1.29).

    Attributes
    ----------
    fc_1 : str | None
        FC.1 (opt) - Financial Class Code (IS)

    fc_2 : TS | None
        FC.2 (opt) - Effective Date (TS)
    """

    datatype_id = 'FC'
    version = '2.5.1'

    fc_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fc_1",
            "financial_class_code",
            "FC.1",
        ),
        serialization_alias="FC.1",
        title="Financial Class Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fc_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fc_2",
            "effective_date",
            "FC.2",
        ),
        serialization_alias="FC.2",
        title="Effective Date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
