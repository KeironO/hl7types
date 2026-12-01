"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: NSC
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.HD import HD


class NSC(HL7Segment):
    """Application status change (S14.4.2).

    Attributes
    ----------
    nsc_1 : str
        NSC.1 - Application Change Type (IS) R S14.4.2.1 | 0409 - Application change type

    nsc_2 : str | None
        NSC.2 - Current CPU (ST) NA S14.4.2.2

    nsc_3 : str | None
        NSC.3 - Current Fileserver (ST) NA S14.4.2.3

    nsc_4 : HD | None
        NSC.4 - Current Application (HD) NA S14.4.2.4

    nsc_5 : HD | None
        NSC.5 - Current Facility (HD) NA S14.4.2.5

    nsc_6 : str | None
        NSC.6 - New CPU (ST) NA S14.4.2.6

    nsc_7 : str | None
        NSC.7 - New Fileserver (ST) NA S14.4.2.7

    nsc_8 : HD | None
        NSC.8 - New Application (HD) NA S14.4.2.8

    nsc_9 : HD | None
        NSC.9 - New Facility (HD) NA S14.4.2.9
    """

    segment_id = 'NSC'
    version = '2.4'

    nsc_1: str = Field(
        validation_alias=AliasChoices(
            "nsc_1",
            "application_change_type",
            "NSC.1",
        ),
        serialization_alias="NSC.1",
        title="Application Change Type",
        description=(
            "R | Item #01188 | Table 0409 - Application change type | LEN:4"
        ),
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    nsc_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nsc_2",
            "current_cpu",
            "NSC.2",
        ),
        serialization_alias="NSC.2",
        title="Current CPU",
        description="NA | Item #01189 | LEN:30",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nsc_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nsc_3",
            "current_fileserver",
            "NSC.3",
        ),
        serialization_alias="NSC.3",
        title="Current Fileserver",
        description="NA | Item #01190 | LEN:30",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nsc_4: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nsc_4",
            "current_application",
            "NSC.4",
        ),
        serialization_alias="NSC.4",
        title="Current Application",
        description="NA | Item #01191",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nsc_5: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nsc_5",
            "current_facility",
            "NSC.5",
        ),
        serialization_alias="NSC.5",
        title="Current Facility",
        description="NA | Item #01192",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nsc_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nsc_6",
            "new_cpu",
            "NSC.6",
        ),
        serialization_alias="NSC.6",
        title="New CPU",
        description="NA | Item #01193 | LEN:30",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nsc_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nsc_7",
            "new_fileserver",
            "NSC.7",
        ),
        serialization_alias="NSC.7",
        title="New Fileserver",
        description="NA | Item #01194 | LEN:30",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nsc_8: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nsc_8",
            "new_application",
            "NSC.8",
        ),
        serialization_alias="NSC.8",
        title="New Application",
        description="NA | Item #01195",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    nsc_9: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "nsc_9",
            "new_facility",
            "NSC.9",
        ),
        serialization_alias="NSC.9",
        title="New Facility",
        description="NA | Item #01196",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
