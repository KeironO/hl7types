"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: QPD
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.varies import varies


class QPD(HL7Segment):
    """Query Parameter Definition (S5.5.4).

    Attributes
    ----------
    qpd_1 : CWE
        QPD.1 - Message Query Name (CWE) R S5.5.2.3 | 0471 - Query name

    qpd_2 : str | None
        QPD.2 - Query Tag (ST) C S5.5.2.1

    qpd_3 : varies | None
        QPD.3 - User Parameters (in successive fields) (varies) O S5.5.4.3
    """

    segment_id = 'QPD'
    version = '2.6'

    qpd_1: CWE = Field(
        validation_alias=AliasChoices(
            "qpd_1",
            "message_query_name",
            "QPD.1",
        ),
        serialization_alias="QPD.1",
        title="Message Query Name",
        description="R | Item #01375 | Table 0471 - Query name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    qpd_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qpd_2",
            "query_tag",
            "QPD.2",
        ),
        serialization_alias="QPD.2",
        title="Query Tag",
        description="C | Item #00696 | LEN:32",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    qpd_3: Optional[varies] = Field(
        default=None,
        validation_alias=AliasChoices(
            "qpd_3",
            "user_parameters_in_successive_fields",
            "QPD.3",
        ),
        serialization_alias="QPD.3",
        title="User Parameters (in successive fields)",
        description="O | Item #01435",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'varies', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
