"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SPR
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.QIP import QIP


class SPR(HL7Segment):
    """SPR - stored procedure request definition segment (S2.24.20).

    Attributes
    ----------
    spr_1 : str | None
        SPR.1 - Query Tag (ST) O S2.24.22.1

    spr_2 : str
        SPR.2 - Query/ Response Format Code (ID) R S2.24.20.2 | 0106 - Query/response format code

    spr_3 : CE
        SPR.3 - Stored Procedure Name (CE) R S2.24.20.3

    spr_4 : list[QIP] | None
        SPR.4 - Input Parameter List (QIP) O rep S2.24.21.3
    """

    segment_id = 'SPR'
    version = '2.3.1'

    spr_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "spr_1",
            "query_tag",
            "SPR.1",
        ),
        serialization_alias="SPR.1",
        title="Query Tag",
        description="O | Item #00696 | LEN:32",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    spr_2: str = Field(
        validation_alias=AliasChoices(
            "spr_2",
            "query_response_format_code",
            "SPR.2",
        ),
        serialization_alias="SPR.2",
        title="Query/ Response Format Code",
        description=(
            "R | Item #00697 | Table 0106 - Query/response format code | LEN:1"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    spr_3: CE = Field(
        validation_alias=AliasChoices(
            "spr_3",
            "stored_procedure_name",
            "SPR.3",
        ),
        serialization_alias="SPR.3",
        title="Stored Procedure Name",
        description="R | Item #00704",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    spr_4: Optional[List[QIP]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "spr_4",
            "input_parameter_list",
            "SPR.4",
        ),
        serialization_alias="SPR.4",
        title="Input Parameter List",
        description="O | Item #00705",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'QIP', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
