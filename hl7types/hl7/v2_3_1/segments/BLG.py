"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: BLG
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CCD import CCD
from ..datatypes.CX import CX


class BLG(HL7Segment):
    """BLG - billing segment (S4.3.2).

    Attributes
    ----------
    blg_1 : CCD | None
        BLG.1 - When to Charge (CCD) O S4.3.2.1 | 0100 - When to charge

    blg_2 : str | None
        BLG.2 - Charge Type (ID) O S4.3.2.2 | 0122 - Charge type

    blg_3 : CX | None
        BLG.3 - Account ID (CX) O S4.3.2.3
    """

    segment_id = 'BLG'
    version = '2.3.1'

    blg_1: Optional[CCD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "blg_1",
            "when_to_charge",
            "BLG.1",
        ),
        serialization_alias="BLG.1",
        title="When to Charge",
        description="O | Item #00234 | Table 0100 - When to charge",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CCD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    blg_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "blg_2",
            "charge_type",
            "BLG.2",
        ),
        serialization_alias="BLG.2",
        title="Charge Type",
        description="O | Item #00235 | Table 0122 - Charge type | LEN:50",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    blg_3: Optional[CX] = Field(
        default=None,
        validation_alias=AliasChoices(
            "blg_3",
            "account_id",
            "BLG.3",
        ),
        serialization_alias="BLG.3",
        title="Account ID",
        description="O | Item #00236",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
