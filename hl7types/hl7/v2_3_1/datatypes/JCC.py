"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: JCC
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class JCC(HL7Composite):
    """Job code/class (S2.8.23).

    Attributes
    ----------
    jcc_1 : str | None
        JCC.1 (opt) - job code (IS)

    jcc_2 : str | None
        JCC.2 (opt) - job class (IS)
    """

    datatype_id = 'JCC'
    version = '2.3.1'

    jcc_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "jcc_1",
            "job_code",
            "JCC.1",
        ),
        serialization_alias="JCC.1",
        title="job code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    jcc_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "jcc_2",
            "job_class",
            "JCC.2",
        ),
        serialization_alias="JCC.2",
        title="job class",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
