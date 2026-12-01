"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: PSS
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CP import CP
from ..datatypes.EI import EI

_RE_SI = re.compile(r'\d*')


class PSS(HL7Segment):
    """Product/Service Section (S16.4.4).

    Attributes
    ----------
    pss_1 : EI
        PSS.1 - Provider Product/Service Section Number (EI) R S16.4.4.1

    pss_2 : EI | None
        PSS.2 - Payer Product/Service Section Number (EI) O S16.4.4.2

    pss_3 : str
        PSS.3 - Product/Service Section Sequence Number (SI) R S16.4.4.3

    pss_4 : CP
        PSS.4 - Billed Amount (CP) R S16.4.4.4

    pss_5 : str
        PSS.5 - Section Description or Heading (ST) R S16.4.4.5
    """

    segment_id = 'PSS'
    version = '2.6'

    pss_1: EI = Field(
        validation_alias=AliasChoices(
            "pss_1",
            "provider_product_service_section_number",
            "PSS.1",
        ),
        serialization_alias="PSS.1",
        title="Provider Product/Service Section Number",
        description="R | Item #01946",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pss_2: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pss_2",
            "payer_product_service_section_number",
            "PSS.2",
        ),
        serialization_alias="PSS.2",
        title="Payer Product/Service Section Number",
        description="O | Item #01947",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pss_3: str = Field(
        validation_alias=AliasChoices(
            "pss_3",
            "product_service_section_sequence_number",
            "PSS.3",
        ),
        serialization_alias="PSS.3",
        title="Product/Service Section Sequence Number",
        description="R | Item #01948 | LEN:4",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pss_4: CP = Field(
        validation_alias=AliasChoices(
            "pss_4",
            "billed_amount",
            "PSS.4",
        ),
        serialization_alias="PSS.4",
        title="Billed Amount",
        description="R | Item #01949",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CP', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pss_5: str = Field(
        validation_alias=AliasChoices(
            "pss_5",
            "section_description_or_heading",
            "PSS.5",
        ),
        serialization_alias="PSS.5",
        title="Section Description or Heading",
        description="R | Item #02043 | LEN:254",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    @field_validator("pss_3", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    model_config = ConfigDict(populate_by_name=True)
