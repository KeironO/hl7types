"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MFE
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.TS import TS


class MFE(HL7Segment):
    """Master File Entry (S8.5.2).

    Attributes
    ----------
    mfe_1 : str
        MFE.1 - Record-Level Event Code (ID) R S8.5.2.1 | 0180 - Record-level event code

    mfe_2 : str | None
        MFE.2 - MFN Control ID (ST) C S8.5.2.2

    mfe_3 : TS | None
        MFE.3 - Effective Date/Time (TS) O S8.5.1.5

    mfe_4 : list[str]
        MFE.4 - Primary Key Value - MFE (var) R rep S8.5.2.4 | 9999 - no table for CE

    mfe_5 : list[str]
        MFE.5 - Primary Key Value Type (ID) R rep S8.5.2.5 | 0355 - Primary key value type
    """

    segment_id = 'MFE'
    version = '2.5.1'

    mfe_1: str = Field(
        validation_alias=AliasChoices(
            "mfe_1",
            "record_level_event_code",
            "MFE.1",
        ),
        serialization_alias="MFE.1",
        title="Record-Level Event Code",
        description=(
            "R | Item #00664 | Table 0180 - Record-level event code | LEN:3"
        ),
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    mfe_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mfe_2",
            "mfn_control_id",
            "MFE.2",
        ),
        serialization_alias="MFE.2",
        title="MFN Control ID",
        description="C | Item #00665 | LEN:20",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mfe_3: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "mfe_3",
            "effective_date_time",
            "MFE.3",
        ),
        serialization_alias="MFE.3",
        title="Effective Date/Time",
        description="O | Item #00662",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    mfe_4: List[str] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "mfe_4",
            "primary_key_value_mfe",
            "MFE.4",
        ),
        serialization_alias="MFE.4",
        title="Primary Key Value - MFE",
        description="R | Item #00667 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'var', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    mfe_5: List[str] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "mfe_5",
            "primary_key_value_type",
            "MFE.5",
        ),
        serialization_alias="MFE.5",
        title="Primary Key Value Type",
        description=(
            "R | Item #01319 | Table 0355 - Primary key value type | LEN:3"
        ),
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
