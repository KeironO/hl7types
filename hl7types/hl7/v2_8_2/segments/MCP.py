"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MCP
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.MO import MO

_RE_SI = re.compile(r'\d*')


class MCP(HL7Segment):
    """Master File Coverage (S8.8.18).

    Attributes
    ----------
    mcp_1 : str
        MCP.1 - Set ID - MCP (SI) R S8.8.18.1

    mcp_2 : CWE
        MCP.2 - Producer's Service/Test/Observation ID (CWE) R S8.8.18.2

    mcp_3 : MO | None
        MCP.3 - Universal Service Price Range - Low Value (MO) O S8.8.18.3

    mcp_4 : MO | None
        MCP.4 - Universal Service Price Range - High Value (MO) O S8.8.18.4

    mcp_5 : str | None
        MCP.5 - Reason for Universal Service Cost Range (ST) C S8.8.18.5
    """

    segment_id = 'MCP'
    version = '2.8.2'

    mcp_1: str = Field(
        validation_alias=AliasChoices(
            "mcp_1",
            "set_id_mcp",
            "MCP.1",
        ),
        serialization_alias="MCP.1",
        title="Set ID - MCP",
        description="R | Item #03468 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    mcp_2: CWE = Field(
        validation_alias=AliasChoices(
            "mcp_2",
            "producer_s_service_test_observation_id",
            "MCP.2",
        ),
        serialization_alias="MCP.2",
        title="Producer's Service/Test/Observation ID",
        description="R | Item #00587",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    mcp_3: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mcp_3",
            "universal_service_price_range_low_value",
            "MCP.3",
        ),
        serialization_alias="MCP.3",
        title="Universal Service Price Range - Low Value",
        description="O | Item #03469",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mcp_4: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mcp_4",
            "universal_service_price_range_high_value",
            "MCP.4",
        ),
        serialization_alias="MCP.4",
        title="Universal Service Price Range - High Value",
        description="O | Item #03470",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mcp_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mcp_5",
            "reason_for_universal_service_cost_range",
            "MCP.5",
        ),
        serialization_alias="MCP.5",
        title="Reason for Universal Service Cost Range",
        description="C | Item #03471",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("mcp_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    model_config = ConfigDict(populate_by_name=True)
