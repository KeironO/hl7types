"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RXR
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CWE import CWE


class RXR(HL7Segment):
    """Pharmacy/Treatment Route (S4.14.2).

    Attributes
    ----------
    rxr_1 : CE
        RXR.1 - Route (CE) R S4.14.2.1 | 0162 - Route of Administration

    rxr_2 : CWE | None
        RXR.2 - Administration Site (CWE) O S4.14.2.2 | 0163 - Body site

    rxr_3 : CE | None
        RXR.3 - Administration Device (CE) O S4.14.2.3 | 0164 - Administration Device

    rxr_4 : CWE | None
        RXR.4 - Administration Method (CWE) O S4.14.2.4 | 0165 - Administration Method

    rxr_5 : CE | None
        RXR.5 - Routing Instruction (CE) O S4.14.2.5

    rxr_6 : CWE | None
        RXR.6 - Administration Site Modifier (CWE) O S4.14.2.6 | 0495 - Body Site Modifier
    """

    segment_id = 'RXR'
    version = '2.5.1'

    rxr_1: CE = Field(
        validation_alias=AliasChoices(
            "rxr_1",
            "route",
            "RXR.1",
        ),
        serialization_alias="RXR.1",
        title="Route",
        description="R | Item #00309 | Table 0162 - Route of Administration",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxr_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxr_2",
            "administration_site",
            "RXR.2",
        ),
        serialization_alias="RXR.2",
        title="Administration Site",
        description="O | Item #00310 | Table 0163 - Body site",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxr_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxr_3",
            "administration_device",
            "RXR.3",
        ),
        serialization_alias="RXR.3",
        title="Administration Device",
        description="O | Item #00311 | Table 0164 - Administration Device",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxr_4: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxr_4",
            "administration_method",
            "RXR.4",
        ),
        serialization_alias="RXR.4",
        title="Administration Method",
        description="O | Item #00312 | Table 0165 - Administration Method",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxr_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxr_5",
            "routing_instruction",
            "RXR.5",
        ),
        serialization_alias="RXR.5",
        title="Routing Instruction",
        description="O | Item #01315",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxr_6: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxr_6",
            "administration_site_modifier",
            "RXR.6",
        ),
        serialization_alias="RXR.6",
        title="Administration Site Modifier",
        description="O | Item #01670 | Table 0495 - Body Site Modifier",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
