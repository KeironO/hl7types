"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: DRG
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.CNE import CNE
from ..datatypes.CP import CP
from ..datatypes.CWE import CWE
from ..datatypes.MO import MO
from ..datatypes.XPN import XPN

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class DRG(HL7Segment):
    """Diagnosis Related Group (S6.5.3).

    Attributes
    ----------
    drg_1 : CNE | None
        DRG.1 - Diagnostic Related Group (CNE) O S6.5.3.1 | 0055 - Diagnosis related group

    drg_2 : str | None
        DRG.2 - DRG Assigned Date/Time (DTM) O S6.5.3.2

    drg_3 : str | None
        DRG.3 - DRG Approval Indicator (ID) O S6.5.3.3 | 0136 - Yes/no indicator

    drg_4 : str | None
        DRG.4 - DRG Grouper Review Code (IS) O S6.5.3.4 | 0056 - DRG grouper review code

    drg_5 : CWE | None
        DRG.5 - Outlier Type (CWE) O S6.5.3.5 | 0083 - Outlier Type

    drg_6 : str | None
        DRG.6 - Outlier Days (NM) O S6.5.3.6

    drg_7 : CP | None
        DRG.7 - Outlier Cost (CP) O S6.5.15.5

    drg_8 : str | None
        DRG.8 - DRG Payor (IS) O S6.5.3.8 | 0229 - DRG Payor

    drg_9 : CP | None
        DRG.9 - Outlier Reimbursement (CP) O S6.5.3.9

    drg_10 : str | None
        DRG.10 - Confidential Indicator (ID) O S6.5.2.18 | 0136 - Yes/no indicator

    drg_11 : str | None
        DRG.11 - DRG Transfer Type (IS) O S6.5.3.11 | 0415 - DRG Transfer Type

    drg_12 : XPN | None
        DRG.12 - Name of Coder (XPN) O S6.5.3.12

    drg_13 : CWE | None
        DRG.13 - Grouper Status (CWE) O S6.5.3.13 | 0734 - Grouper Status

    drg_14 : CWE | None
        DRG.14 - PCCL Value Code (CWE) O S6.5.3.14 | 0728 - CCL Value

    drg_15 : str | None
        DRG.15 - Effective Weight (NM) O S6.5.3.15

    drg_16 : MO | None
        DRG.16 - Monetary Amount (MO) O S6.5.3.16

    drg_17 : str | None
        DRG.17 - Status Patient (IS) O S6.5.3.17 | 0739 - Status Patient

    drg_18 : str | None
        DRG.18 - Grouper Software Name (ST) O S6.5.3.18

    drg_19 : str | None
        DRG.19 - Grouper Software Version (ST) O S6.5.3.19

    drg_20 : str | None
        DRG.20 - Status Financial Calculation (IS) O S6.5.3.20 | 0742 - DRG Status Financial Calculation

    drg_21 : MO | None
        DRG.21 - Relative Discount/Surcharge (MO) O S6.5.3.21

    drg_22 : MO | None
        DRG.22 - Basic Charge (MO) O S6.5.3.22

    drg_23 : MO | None
        DRG.23 - Total Charge (MO) O S6.5.3.23

    drg_24 : MO | None
        DRG.24 - Discount/Surcharge (MO) O S6.5.3.24

    drg_25 : str | None
        DRG.25 - Calculated Days (NM) O S6.5.3.25

    drg_26 : str | None
        DRG.26 - Status Gender (IS) O S6.5.3.26 | 0749 - DRG Grouping Status

    drg_27 : str | None
        DRG.27 - Status Age (IS) O S6.5.3.27 | 0749 - DRG Grouping Status

    drg_28 : str | None
        DRG.28 - Status Length of Stay (IS) O S6.5.3.28 | 0749 - DRG Grouping Status

    drg_29 : str | None
        DRG.29 - Status Same Day Flag (IS) O S6.5.3.29 | 0749 - DRG Grouping Status

    drg_30 : str | None
        DRG.30 - Status Separation Mode (IS) O S6.5.3.30 | 0749 - DRG Grouping Status

    drg_31 : str | None
        DRG.31 - Status Weight at Birth (IS) O S6.5.3.31 | 0755 - Status Weight At Birth

    drg_32 : str | None
        DRG.32 - Status Respiration Minutes (IS) O S6.5.3.32 | 0757 - Status Respiration Minutes

    drg_33 : str | None
        DRG.33 - Status Admission (IS) O S6.5.3.33 | 0759 - Status Admission
    """

    segment_id = 'DRG'
    version = '2.6'

    drg_1: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_1",
            "diagnostic_related_group",
            "DRG.1",
        ),
        serialization_alias="DRG.1",
        title="Diagnostic Related Group",
        description="O | Item #00382 | Table 0055 - Diagnosis related group",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_2",
            "drg_assigned_date_time",
            "DRG.2",
        ),
        serialization_alias="DRG.2",
        title="DRG Assigned Date/Time",
        description="O | Item #00769 | LEN:24",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_3",
            "drg_approval_indicator",
            "DRG.3",
        ),
        serialization_alias="DRG.3",
        title="DRG Approval Indicator",
        description="O | Item #00383 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_4",
            "drg_grouper_review_code",
            "DRG.4",
        ),
        serialization_alias="DRG.4",
        title="DRG Grouper Review Code",
        description=(
            "O | Item #00384 | Table 0056 - DRG grouper review code | LEN:2"
        ),
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_5: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_5",
            "outlier_type",
            "DRG.5",
        ),
        serialization_alias="DRG.5",
        title="Outlier Type",
        description="O | Item #00385 | Table 0083 - Outlier Type",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_6",
            "outlier_days",
            "DRG.6",
        ),
        serialization_alias="DRG.6",
        title="Outlier Days",
        description="O | Item #00386 | LEN:3",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_7: Optional[CP] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_7",
            "outlier_cost",
            "DRG.7",
        ),
        serialization_alias="DRG.7",
        title="Outlier Cost",
        description="O | Item #00387",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CP', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_8",
            "drg_payor",
            "DRG.8",
        ),
        serialization_alias="DRG.8",
        title="DRG Payor",
        description="O | Item #00770 | Table 0229 - DRG Payor | LEN:1",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_9: Optional[CP] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_9",
            "outlier_reimbursement",
            "DRG.9",
        ),
        serialization_alias="DRG.9",
        title="Outlier Reimbursement",
        description="O | Item #00771",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CP', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_10",
            "confidential_indicator",
            "DRG.10",
        ),
        serialization_alias="DRG.10",
        title="Confidential Indicator",
        description="O | Item #00767 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_11",
            "drg_transfer_type",
            "DRG.11",
        ),
        serialization_alias="DRG.11",
        title="DRG Transfer Type",
        description="O | Item #01500 | Table 0415 - DRG Transfer Type | LEN:21",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_12: Optional[XPN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_12",
            "name_of_coder",
            "DRG.12",
        ),
        serialization_alias="DRG.12",
        title="Name of Coder",
        description="O | Item #02156",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'XPN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_13: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_13",
            "grouper_status",
            "DRG.13",
        ),
        serialization_alias="DRG.13",
        title="Grouper Status",
        description="O | Item #02157 | Table 0734 - Grouper Status",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_14: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_14",
            "pccl_value_code",
            "DRG.14",
        ),
        serialization_alias="DRG.14",
        title="PCCL Value Code",
        description="O | Item #02158 | Table 0728 - CCL Value",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_15: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_15",
            "effective_weight",
            "DRG.15",
        ),
        serialization_alias="DRG.15",
        title="Effective Weight",
        description="O | Item #02159 | LEN:5",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_16: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_16",
            "monetary_amount",
            "DRG.16",
        ),
        serialization_alias="DRG.16",
        title="Monetary Amount",
        description="O | Item #02160",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_17: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_17",
            "status_patient",
            "DRG.17",
        ),
        serialization_alias="DRG.17",
        title="Status Patient",
        description="O | Item #02161 | Table 0739 - Status Patient | LEN:20",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_18: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_18",
            "grouper_software_name",
            "DRG.18",
        ),
        serialization_alias="DRG.18",
        title="Grouper Software Name",
        description="O | Item #02162 | LEN:100",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_19: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_19",
            "grouper_software_version",
            "DRG.19",
        ),
        serialization_alias="DRG.19",
        title="Grouper Software Version",
        description="O | Item #02282 | LEN:100",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_20: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_20",
            "status_financial_calculation",
            "DRG.20",
        ),
        serialization_alias="DRG.20",
        title="Status Financial Calculation",
        description=(
            "O | Item #02163 | Table 0742 - DRG Status Financial Calculation | "
            "LEN:20"
        ),
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_21: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_21",
            "relative_discount_surcharge",
            "DRG.21",
        ),
        serialization_alias="DRG.21",
        title="Relative Discount/Surcharge",
        description="O | Item #02164",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_22: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_22",
            "basic_charge",
            "DRG.22",
        ),
        serialization_alias="DRG.22",
        title="Basic Charge",
        description="O | Item #02165",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_23: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_23",
            "total_charge",
            "DRG.23",
        ),
        serialization_alias="DRG.23",
        title="Total Charge",
        description="O | Item #02166",
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_24: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_24",
            "discount_surcharge",
            "DRG.24",
        ),
        serialization_alias="DRG.24",
        title="Discount/Surcharge",
        description="O | Item #02167",
        json_schema_extra={"hl7_position": 24, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_25: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_25",
            "calculated_days",
            "DRG.25",
        ),
        serialization_alias="DRG.25",
        title="Calculated Days",
        description="O | Item #02168 | LEN:5",
        json_schema_extra={"hl7_position": 25, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_26: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_26",
            "status_gender",
            "DRG.26",
        ),
        serialization_alias="DRG.26",
        title="Status Gender",
        description=(
            "O | Item #02169 | Table 0749 - DRG Grouping Status | LEN:20"
        ),
        json_schema_extra={"hl7_position": 26, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_27: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_27",
            "status_age",
            "DRG.27",
        ),
        serialization_alias="DRG.27",
        title="Status Age",
        description=(
            "O | Item #02170 | Table 0749 - DRG Grouping Status | LEN:20"
        ),
        json_schema_extra={"hl7_position": 27, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_28: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_28",
            "status_length_of_stay",
            "DRG.28",
        ),
        serialization_alias="DRG.28",
        title="Status Length of Stay",
        description=(
            "O | Item #02171 | Table 0749 - DRG Grouping Status | LEN:20"
        ),
        json_schema_extra={"hl7_position": 28, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_29: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_29",
            "status_same_day_flag",
            "DRG.29",
        ),
        serialization_alias="DRG.29",
        title="Status Same Day Flag",
        description=(
            "O | Item #02172 | Table 0749 - DRG Grouping Status | LEN:20"
        ),
        json_schema_extra={"hl7_position": 29, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_30: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_30",
            "status_separation_mode",
            "DRG.30",
        ),
        serialization_alias="DRG.30",
        title="Status Separation Mode",
        description=(
            "O | Item #02173 | Table 0749 - DRG Grouping Status | LEN:20"
        ),
        json_schema_extra={"hl7_position": 30, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_31: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_31",
            "status_weight_at_birth",
            "DRG.31",
        ),
        serialization_alias="DRG.31",
        title="Status Weight at Birth",
        description=(
            "O | Item #02174 | Table 0755 - Status Weight At Birth | LEN:20"
        ),
        json_schema_extra={"hl7_position": 31, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_32: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_32",
            "status_respiration_minutes",
            "DRG.32",
        ),
        serialization_alias="DRG.32",
        title="Status Respiration Minutes",
        description=(
            "O | Item #02175 | Table 0757 - Status Respiration Minutes | LEN:20"
        ),
        json_schema_extra={"hl7_position": 32, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    drg_33: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "drg_33",
            "status_admission",
            "DRG.33",
        ),
        serialization_alias="DRG.33",
        title="Status Admission",
        description="O | Item #02176 | Table 0759 - Status Admission | LEN:20",
        json_schema_extra={"hl7_position": 33, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("drg_2", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    @field_validator("drg_6", "drg_15", "drg_25", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
