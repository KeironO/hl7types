"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: CQ_QUANTITY
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class CQ_QUANTITY(HL7Composite):
    """Cq für mengenangaben.

    Attributes
    ----------
    cq_quantity_1 : str | None
        CQ_QUANTITY.1 (opt) - quantity (ST)

    cq_quantity_2 : str | None
        CQ_QUANTITY.2 (opt) - units (ST)
    """

    datatype_id = 'CQ_QUANTITY'
    version = '2.2'

    cq_quantity_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cq_quantity_1",
            "quantity",
            "CQ_QUANTITY.1",
        ),
        serialization_alias="CQ_QUANTITY.1",
        title="quantity",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cq_quantity_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cq_quantity_2",
            "units",
            "CQ_QUANTITY.2",
        ),
        serialization_alias="CQ_QUANTITY.2",
        title="units",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
