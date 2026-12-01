"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: VAR
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.EI import EI
from ..datatypes.TS import TS
from ..datatypes.XCN import XCN


class VAR(HL7Segment):
    """Variance (S12.4.5).

    Attributes
    ----------
    var_1 : EI
        VAR.1 - Variance Instance ID (EI) R S12.4.5.1

    var_2 : TS
        VAR.2 - Documented Date/Time (TS) R S12.4.5.2

    var_3 : TS | None
        VAR.3 - Stated Variance Date/Time (TS) O S12.4.5.3

    var_4 : list[XCN] | None
        VAR.4 - Variance Originator (XCN) O rep S12.4.5.4

    var_5 : CE | None
        VAR.5 - Variance Classification (CE) O S12.4.5.5

    var_6 : list[str] | None
        VAR.6 - Variance Description (ST) O rep S12.4.5.6
    """

    segment_id = 'VAR'
    version = '2.5.1'

    var_1: EI = Field(
        validation_alias=AliasChoices(
            "var_1",
            "variance_instance_id",
            "VAR.1",
        ),
        serialization_alias="VAR.1",
        title="Variance Instance ID",
        description="R | Item #01212",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'EI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    var_2: TS = Field(
        validation_alias=AliasChoices(
            "var_2",
            "documented_date_time",
            "VAR.2",
        ),
        serialization_alias="VAR.2",
        title="Documented Date/Time",
        description="R | Item #01213",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    var_3: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "var_3",
            "stated_variance_date_time",
            "VAR.3",
        ),
        serialization_alias="VAR.3",
        title="Stated Variance Date/Time",
        description="O | Item #01214",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    var_4: Optional[List[XCN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "var_4",
            "variance_originator",
            "VAR.4",
        ),
        serialization_alias="VAR.4",
        title="Variance Originator",
        description="O | Item #01215",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    var_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "var_5",
            "variance_classification",
            "VAR.5",
        ),
        serialization_alias="VAR.5",
        title="Variance Classification",
        description="O | Item #01216",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    var_6: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "var_6",
            "variance_description",
            "VAR.6",
        ),
        serialization_alias="VAR.6",
        title="Variance Description",
        description="O | Item #01217 | LEN:512",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
