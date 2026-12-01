"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: NPU
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.PL import PL


class NPU(HL7Segment):
    """Bed Status Update (S3.4.9).

    Attributes
    ----------
    npu_1 : PL
        NPU.1 - Bed Location (PL) R S3.4.9.1

    npu_2 : CWE | None
        NPU.2 - Bed Status (CWE) O S3.4.9.2 | 0116 - Bed Status
    """

    segment_id = 'NPU'
    version = '2.8.2'

    npu_1: PL = Field(
        validation_alias=AliasChoices(
            "npu_1",
            "bed_location",
            "NPU.1",
        ),
        serialization_alias="NPU.1",
        title="Bed Location",
        description="R | Item #00209",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'PL', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    npu_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "npu_2",
            "bed_status",
            "NPU.2",
        ),
        serialization_alias="NPU.2",
        title="Bed Status",
        description="O | Item #00170 | Table 0116 - Bed Status",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
