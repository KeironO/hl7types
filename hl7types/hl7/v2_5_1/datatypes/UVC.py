"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: UVC
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CNE import CNE
from .MO import MO


class UVC(HL7Composite):
    """Ub value code and amount (S2.A.1.79).

    Attributes
    ----------
    uvc_1 : CNE | None
        UVC.1 (opt) - Value Code (CNE)

    uvc_2 : MO | None
        UVC.2 (opt) - Value Amount (MO)
    """

    datatype_id = 'UVC'
    version = '2.5.1'

    uvc_1: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "uvc_1",
            "value_code",
            "UVC.1",
        ),
        serialization_alias="UVC.1",
        title="Value Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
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

    model_config = ConfigDict(populate_by_name=True)
