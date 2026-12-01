"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OVR
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.XCN import XCN


class OVR(HL7Segment):
    """Override Segment (S2.15.11).

    Attributes
    ----------
    ovr_1 : CWE | None
        OVR.1 - Business Rule Override Type (CWE) O S2.15.11.1 | 0518 - Override type

    ovr_2 : CWE | None
        OVR.2 - Business Rule Override Code (CWE) O S2.15.11.2 | 0521 - Override code

    ovr_3 : str | None
        OVR.3 - Override Comments (TX) O S2.15.11.3

    ovr_4 : XCN | None
        OVR.4 - Override Entered By (XCN) O S2.15.11.4

    ovr_5 : XCN | None
        OVR.5 - Override Authorized By (XCN) O S2.15.11.5
    """

    segment_id = 'OVR'
    version = '2.5.1'

    ovr_1: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ovr_1",
            "business_rule_override_type",
            "OVR.1",
        ),
        serialization_alias="OVR.1",
        title="Business Rule Override Type",
        description="O | Item #01829 | Table 0518 - Override type",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ovr_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ovr_2",
            "business_rule_override_code",
            "OVR.2",
        ),
        serialization_alias="OVR.2",
        title="Business Rule Override Code",
        description="O | Item #01830 | Table 0521 - Override code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ovr_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ovr_3",
            "override_comments",
            "OVR.3",
        ),
        serialization_alias="OVR.3",
        title="Override Comments",
        description="O | Item #01831",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ovr_4: Optional[XCN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ovr_4",
            "override_entered_by",
            "OVR.4",
        ),
        serialization_alias="OVR.4",
        title="Override Entered By",
        description="O | Item #01832",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ovr_5: Optional[XCN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ovr_5",
            "override_authorized_by",
            "OVR.5",
        ),
        serialization_alias="OVR.5",
        title="Override Authorized By",
        description="O | Item #01833",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
