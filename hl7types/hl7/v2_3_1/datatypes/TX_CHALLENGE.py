"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: TX_CHALLENGE
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class TX_CHALLENGE(HL7Composite):
    """Challenge information (S8.7.3.44).

    Attributes
    ----------
    tx_challenge_1 : str | None
        TX_CHALLENGE.1 (opt) - ??????????? (TX)

    tx_challenge_2 : str | None
        TX_CHALLENGE.2 (opt) - ??????????? (TX)
    """

    datatype_id = 'TX_CHALLENGE'
    version = '2.3.1'

    tx_challenge_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tx_challenge_1",
            "field_",
            "TX_CHALLENGE.1",
        ),
        serialization_alias="TX_CHALLENGE.1",
        title="???????????",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tx_challenge_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tx_challenge_2",
            "field_",
            "TX_CHALLENGE.2",
        ),
        serialization_alias="TX_CHALLENGE.2",
        title="???????????",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
