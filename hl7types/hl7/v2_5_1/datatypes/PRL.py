"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: PRL
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE


class PRL(HL7Composite):
    """Parent result link (S2.A.1.56).

    Attributes
    ----------
    prl_1 : CE | None
        PRL.1 (opt) - Parent Observation Identifier (CE)

    prl_2 : str | None
        PRL.2 (opt) - Parent Observation Sub-identifier (ST)

    prl_3 : str | None
        PRL.3 (opt) - Parent Observation Value Descriptor (TX)
    """

    datatype_id = 'PRL'
    version = '2.5.1'

    prl_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prl_1",
            "parent_observation_identifier",
            "PRL.1",
        ),
        serialization_alias="PRL.1",
        title="Parent Observation Identifier",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prl_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prl_2",
            "parent_observation_sub_identifier",
            "PRL.2",
        ),
        serialization_alias="PRL.2",
        title="Parent Observation Sub-identifier",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prl_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prl_3",
            "parent_observation_value_descriptor",
            "PRL.3",
        ),
        serialization_alias="PRL.3",
        title="Parent Observation Value Descriptor",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
