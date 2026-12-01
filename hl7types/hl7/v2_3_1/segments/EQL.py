"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: EQL
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE


class EQL(HL7Segment):
    """EQL - embedded query language segment (S2.24.16.4).

    Attributes
    ----------
    eql_1 : str | None
        EQL.1 - Query Tag (ST) O S2.24.22.1

    eql_2 : str
        EQL.2 - Query/ Response Format Code (ID) R S2.24.20.2 | 0106 - Query/response format code

    eql_3 : CE
        EQL.3 - EQL  Query Name (CE) R S2.24.16.3

    eql_4 : str
        EQL.4 - EQL  Query Statement (ST) R S2.24.16.4
    """

    segment_id = 'EQL'
    version = '2.3.1'

    eql_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "eql_1",
            "query_tag",
            "EQL.1",
        ),
        serialization_alias="EQL.1",
        title="Query Tag",
        description="O | Item #00696 | LEN:32",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    eql_2: str = Field(
        validation_alias=AliasChoices(
            "eql_2",
            "query_response_format_code",
            "EQL.2",
        ),
        serialization_alias="EQL.2",
        title="Query/ Response Format Code",
        description=(
            "R | Item #00697 | Table 0106 - Query/response format code | LEN:1"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    eql_3: CE = Field(
        validation_alias=AliasChoices(
            "eql_3",
            "eql_query_name",
            "EQL.3",
        ),
        serialization_alias="EQL.3",
        title="EQL  Query Name",
        description="R | Item #00709",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    eql_4: str = Field(
        validation_alias=AliasChoices(
            "eql_4",
            "eql_query_statement",
            "EQL.4",
        ),
        serialization_alias="EQL.4",
        title="EQL  Query Statement",
        description="R | Item #00710 | LEN:4096",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
