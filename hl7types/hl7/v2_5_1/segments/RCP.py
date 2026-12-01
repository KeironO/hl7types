"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RCP
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CQ import CQ
from ..datatypes.SRT import SRT
from ..datatypes.TS import TS


class RCP(HL7Segment):
    """Response Control Parameter (S5.5.6).

    Attributes
    ----------
    rcp_1 : str | None
        RCP.1 - Query Priority (ID) O S5.10.5.3.3 | 0091 - Query priority

    rcp_2 : CQ | None
        RCP.2 - Quantity Limited Request (CQ) O S5.10.5.3.7 | 0126 - Quantity limited request

    rcp_3 : CE | None
        RCP.3 - Response Modality (CE) O S5.5.6.3 | 0394 - Response modality

    rcp_4 : TS | None
        RCP.4 - Execution and Delivery Time (TS) C S5.5.6.4

    rcp_5 : str | None
        RCP.5 - Modify Indicator (ID) O S5.5.6.5 | 0395 - Modify indicator

    rcp_6 : list[SRT] | None
        RCP.6 - Sort-by Field (SRT) O rep S5.5.6.6

    rcp_7 : list[str] | None
        RCP.7 - Segment group inclusion (ID) O rep S5.5.6.7
    """

    segment_id = 'RCP'
    version = '2.5.1'

    rcp_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rcp_1",
            "query_priority",
            "RCP.1",
        ),
        serialization_alias="RCP.1",
        title="Query Priority",
        description="O | Item #00027 | Table 0091 - Query priority | LEN:1",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rcp_2: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rcp_2",
            "quantity_limited_request",
            "RCP.2",
        ),
        serialization_alias="RCP.2",
        title="Quantity Limited Request",
        description="O | Item #00031 | Table 0126 - Quantity limited request",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rcp_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rcp_3",
            "response_modality",
            "RCP.3",
        ),
        serialization_alias="RCP.3",
        title="Response Modality",
        description="O | Item #01440 | Table 0394 - Response modality",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rcp_4: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rcp_4",
            "execution_and_delivery_time",
            "RCP.4",
        ),
        serialization_alias="RCP.4",
        title="Execution and Delivery Time",
        description="C | Item #01441",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rcp_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rcp_5",
            "modify_indicator",
            "RCP.5",
        ),
        serialization_alias="RCP.5",
        title="Modify Indicator",
        description="O | Item #01443 | Table 0395 - Modify indicator | LEN:1",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rcp_6: Optional[List[SRT]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rcp_6",
            "sort_by_field",
            "RCP.6",
        ),
        serialization_alias="RCP.6",
        title="Sort-by Field",
        description="O | Item #01624",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'SRT', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rcp_7: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rcp_7",
            "segment_group_inclusion",
            "RCP.7",
        ),
        serialization_alias="RCP.7",
        title="Segment group inclusion",
        description="O | Item #01594 | LEN:256",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
