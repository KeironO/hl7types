"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: NCK
Type: Segment
"""
from __future__ import annotations

from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.TS import TS


class NCK(HL7Segment):
    """System Clock (S14.4.1).

    Attributes
    ----------
    nck_1 : TS
        NCK.1 - System Date/Time (TS) R S14.4.1.1
    """

    segment_id = 'NCK'
    version = '2.5.1'

    nck_1: TS = Field(
        validation_alias=AliasChoices(
            "nck_1",
            "system_date_time",
            "NCK.1",
        ),
        serialization_alias="NCK.1",
        title="System Date/Time",
        description="R | Item #01172",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'TS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
