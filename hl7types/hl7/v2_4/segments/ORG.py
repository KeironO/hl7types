"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ORG
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CX import CX
from ..datatypes.DR import DR

_RE_SI = re.compile(r'\d*')


class ORG(HL7Segment):
    """Practitioner Organization Unit (S15.4.4).

    Attributes
    ----------
    org_1 : str
        ORG.1 - Set ID - ORG (SI) R S15.4.4.1

    org_2 : CE | None
        ORG.2 - Organization Unit Code (CE) O S15.4.4.2 | 0405 - Organization unit

    org_3 : CE | None
        ORG.3 - Organization Unit Type Code - ORG (CE) O S15.4.4.3 | 0474 - Organization unit type - ORG

    org_4 : str | None
        ORG.4 - Primary Org Unit Indicator (ID) O S15.4.4.4 | 0136 - Yes/no indicator

    org_5 : CX | None
        ORG.5 - Practitioner Org Unit Identifier (CX) O S15.4.4.5

    org_6 : CE | None
        ORG.6 - Health Care Provider Type Code (CE) O S15.4.4.6 | 0452 - Health care provider type code

    org_7 : CE | None
        ORG.7 - Health Care Provider Classification Code (CE) O S15.4.4.7 | 0453 - Health care provider classification

    org_8 : CE | None
        ORG.8 - Health Care Provider Area of Specialization Code (CE) O S15.4.4.8 | 0454 - Health care provider area of specialization

    org_9 : DR | None
        ORG.9 - Effective Date Range (DR) O S15.4.4.9

    org_10 : CE | None
        ORG.10 - Employment Status Code (CE) O S15.4.6.20 | 0066 - Employment status

    org_11 : str | None
        ORG.11 - Board Approval Indicator (ID) O S15.4.4.11 | 0136 - Yes/no indicator

    org_12 : str | None
        ORG.12 - Primary Care Physician Indicator (ID) O S15.4.4.12 | 0136 - Yes/no indicator
    """

    segment_id = 'ORG'
    version = '2.4'

    org_1: str = Field(
        validation_alias=AliasChoices(
            "org_1",
            "set_id_org",
            "ORG.1",
        ),
        serialization_alias="ORG.1",
        title="Set ID - ORG",
        description="R | Item #01459 | LEN:60",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    org_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_2",
            "organization_unit_code",
            "ORG.2",
        ),
        serialization_alias="ORG.2",
        title="Organization Unit Code",
        description="O | Item #01460 | Table 0405 - Organization unit",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_3",
            "organization_unit_type_code_org",
            "ORG.3",
        ),
        serialization_alias="ORG.3",
        title="Organization Unit Type Code - ORG",
        description=(
            "O | Item #01625 | Table 0474 - Organization unit type - ORG"
        ),
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_4",
            "primary_org_unit_indicator",
            "ORG.4",
        ),
        serialization_alias="ORG.4",
        title="Primary Org Unit Indicator",
        description="O | Item #01462 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_5: Optional[CX] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_5",
            "practitioner_org_unit_identifier",
            "ORG.5",
        ),
        serialization_alias="ORG.5",
        title="Practitioner Org Unit Identifier",
        description="O | Item #01463",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_6",
            "health_care_provider_type_code",
            "ORG.6",
        ),
        serialization_alias="ORG.6",
        title="Health Care Provider Type Code",
        description=(
            "O | Item #01464 | Table 0452 - Health care provider type code"
        ),
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_7: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_7",
            "health_care_provider_classification_code",
            "ORG.7",
        ),
        serialization_alias="ORG.7",
        title="Health Care Provider Classification Code",
        description=(
            "O | Item #01614 | Table 0453 - Health care provider classification"
        ),
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_8: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_8",
            "health_care_provider_area_of_specialization_code",
            "ORG.8",
        ),
        serialization_alias="ORG.8",
        title="Health Care Provider Area of Specialization Code",
        description=(
            "O | Item #01615 | Table 0454 - Health care provider area of "
            "specialization"
        ),
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_9: Optional[DR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_9",
            "effective_date_range",
            "ORG.9",
        ),
        serialization_alias="ORG.9",
        title="Effective Date Range",
        description="O | Item #01465",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'DR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_10: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_10",
            "employment_status_code",
            "ORG.10",
        ),
        serialization_alias="ORG.10",
        title="Employment Status Code",
        description="O | Item #01276 | Table 0066 - Employment status",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_11",
            "board_approval_indicator",
            "ORG.11",
        ),
        serialization_alias="ORG.11",
        title="Board Approval Indicator",
        description="O | Item #01467 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    org_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "org_12",
            "primary_care_physician_indicator",
            "ORG.12",
        ),
        serialization_alias="ORG.12",
        title="Primary Care Physician Indicator",
        description="O | Item #01468 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("org_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    model_config = ConfigDict(populate_by_name=True)
