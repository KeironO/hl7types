"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: DG1
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CP import CP
from ..datatypes.TS import TS
from ..datatypes.XCN import XCN

_RE_SI = re.compile(r'\d*')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class DG1(HL7Segment):
    """Diagnosis (S6.4.2).

    Attributes
    ----------
    dg1_1 : str
        DG1.1 - Set ID - Diagnosis (SI) R S6.4.2.1

    dg1_2 : str | None
        DG1.2 - Diagnosis Coding Method (ID) O S6.4.2.2 | 0053 - Diagnosis Coding Methed

    dg1_3 : CE | None
        DG1.3 - Diagnosis Code (CE) O S6.4.2.3 | 0051 - Diagnosis Code

    dg1_4 : str | None
        DG1.4 - Diagnosis Description (ST) O S6.4.2.4

    dg1_5 : TS | None
        DG1.5 - Diagnosis Date/Time (TS) O S6.4.2.5

    dg1_6 : str
        DG1.6 - Diagnosis Type (IS) R S6.4.2.6 | 0052 - Diagnosis Type

    dg1_7 : CE | None
        DG1.7 - Major Diagnostic Category (CE) O S6.4.2.7 | 0118 - Major Diagnostic Category

    dg1_8 : CE | None
        DG1.8 - Diagnostic Related Group (CE) O S6.4.2 | 0055 - DRG Code

    dg1_9 : str | None
        DG1.9 - DRG Approval Indicator (ID) O S6.4.2 | 0136 - Yes/No Indicator

    dg1_10 : str | None
        DG1.10 - DRG Grouper Review Code (IS) O S6.4.2 | 0056 - DRG Grouper Review Code

    dg1_11 : CE | None
        DG1.11 - Outlier Type (CE) O S6.4.2 | 0083 - Outlier Type

    dg1_12 : str | None
        DG1.12 - Outlier Days (NM) O S6.4.2

    dg1_13 : CP | None
        DG1.13 - Outlier Cost (CP) O S6.4.2

    dg1_14 : str | None
        DG1.14 - Grouper Version and Type (ST) O S6.4.2.14

    dg1_15 : str | None
        DG1.15 - Diagnosis Priority (NM) O S6.4.2.15

    dg1_16 : list[XCN] | None
        DG1.16 - Diagnosing Clinician (XCN) O rep S6.4.2.16

    dg1_17 : str | None
        DG1.17 - Diagnosis Classification (IS) O S6.4.2.17 | 0228 - Diagnosis Classification

    dg1_18 : str | None
        DG1.18 - Confidential Indicator (ID) O S6.4.2 | 0136 - Yes/No Indicator

    dg1_19 : TS | None
        DG1.19 - Attestation Date/Time (TS) O S6.4.2.19
    """

    segment_id = 'DG1'
    version = '2.3'

    dg1_1: str = Field(
        validation_alias=AliasChoices(
            "dg1_1",
            "set_id_diagnosis",
            "DG1.1",
        ),
        serialization_alias="DG1.1",
        title="Set ID - Diagnosis",
        description="R | Item #00375 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    dg1_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_2",
            "diagnosis_coding_method",
            "DG1.2",
        ),
        serialization_alias="DG1.2",
        title="Diagnosis Coding Method",
        description=(
            "O | Item #00376 | Table 0053 - Diagnosis Coding Methed | LEN:2"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_3",
            "diagnosis_code",
            "DG1.3",
        ),
        serialization_alias="DG1.3",
        title="Diagnosis Code",
        description="O | Item #00377 | Table 0051 - Diagnosis Code",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_4",
            "diagnosis_description",
            "DG1.4",
        ),
        serialization_alias="DG1.4",
        title="Diagnosis Description",
        description="O | Item #00378 | LEN:40",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_5: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_5",
            "diagnosis_date_time",
            "DG1.5",
        ),
        serialization_alias="DG1.5",
        title="Diagnosis Date/Time",
        description="O | Item #00379",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_6: str = Field(
        validation_alias=AliasChoices(
            "dg1_6",
            "diagnosis_type",
            "DG1.6",
        ),
        serialization_alias="DG1.6",
        title="Diagnosis Type",
        description="R | Item #00380 | Table 0052 - Diagnosis Type | LEN:2",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    dg1_7: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_7",
            "major_diagnostic_category",
            "DG1.7",
        ),
        serialization_alias="DG1.7",
        title="Major Diagnostic Category",
        description="O | Item #00381 | Table 0118 - Major Diagnostic Category",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_8: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_8",
            "diagnostic_related_group",
            "DG1.8",
        ),
        serialization_alias="DG1.8",
        title="Diagnostic Related Group",
        description="O | Item #00382 | Table 0055 - DRG Code",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_9",
            "drg_approval_indicator",
            "DG1.9",
        ),
        serialization_alias="DG1.9",
        title="DRG Approval Indicator",
        description="O | Item #00383 | Table 0136 - Yes/No Indicator | LEN:2",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_10",
            "drg_grouper_review_code",
            "DG1.10",
        ),
        serialization_alias="DG1.10",
        title="DRG Grouper Review Code",
        description=(
            "O | Item #00384 | Table 0056 - DRG Grouper Review Code | LEN:2"
        ),
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_11: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_11",
            "outlier_type",
            "DG1.11",
        ),
        serialization_alias="DG1.11",
        title="Outlier Type",
        description="O | Item #00385 | Table 0083 - Outlier Type",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_12",
            "outlier_days",
            "DG1.12",
        ),
        serialization_alias="DG1.12",
        title="Outlier Days",
        description="O | Item #00386 | LEN:3",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_13: Optional[CP] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_13",
            "outlier_cost",
            "DG1.13",
        ),
        serialization_alias="DG1.13",
        title="Outlier Cost",
        description="O | Item #00387",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'CP', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_14: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_14",
            "grouper_version_and_type",
            "DG1.14",
        ),
        serialization_alias="DG1.14",
        title="Grouper Version and Type",
        description="O | Item #00388 | LEN:4",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_15: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_15",
            "diagnosis_priority",
            "DG1.15",
        ),
        serialization_alias="DG1.15",
        title="Diagnosis Priority",
        description="O | Item #00389 | LEN:2",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_16: Optional[List[XCN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_16",
            "diagnosing_clinician",
            "DG1.16",
        ),
        serialization_alias="DG1.16",
        title="Diagnosing Clinician",
        description="O | Item #00390",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    dg1_17: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_17",
            "diagnosis_classification",
            "DG1.17",
        ),
        serialization_alias="DG1.17",
        title="Diagnosis Classification",
        description=(
            "O | Item #00766 | Table 0228 - Diagnosis Classification | LEN:3"
        ),
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_18: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_18",
            "confidential_indicator",
            "DG1.18",
        ),
        serialization_alias="DG1.18",
        title="Confidential Indicator",
        description="O | Item #00767 | Table 0136 - Yes/No Indicator | LEN:1",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dg1_19: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dg1_19",
            "attestation_date_time",
            "DG1.19",
        ),
        serialization_alias="DG1.19",
        title="Attestation Date/Time",
        description="O | Item #00768",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("dg1_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    @field_validator("dg1_12", "dg1_15", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
