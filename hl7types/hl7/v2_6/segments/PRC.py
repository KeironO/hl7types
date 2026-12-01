"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: PRC
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.CP import CP
from ..datatypes.CWE import CWE
from ..datatypes.MO import MO

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')
_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class PRC(HL7Segment):
    """Pricing (S8.10.3).

    Attributes
    ----------
    prc_1 : CWE
        PRC.1 - Primary Key Value-PRC (CWE) R S8.10.3.1 | 0132 - Transaction Code

    prc_2 : list[CWE] | None
        PRC.2 - Facility ID-PRC (CWE) O rep S8.10.3.2 | 0464 - Facility ID

    prc_3 : list[CWE] | None
        PRC.3 - Department (CWE) O rep S15.4.8.8 | 0184 - Department

    prc_4 : list[str] | None
        PRC.4 - Valid Patient Classes (IS) O rep S8.10.3.4 | 0004 - Patient Class

    prc_5 : list[CP] | None
        PRC.5 - Price (CP) C rep S8.10.3.5

    prc_6 : list[str] | None
        PRC.6 - Formula (ST) O rep S8.10.3.6

    prc_7 : str | None
        PRC.7 - Minimum Quantity (NM) O S8.10.3.7

    prc_8 : str | None
        PRC.8 - Maximum Quantity (NM) O S8.10.3.8

    prc_9 : MO | None
        PRC.9 - Minimum Price (MO) O S8.10.3.9

    prc_10 : MO | None
        PRC.10 - Maximum Price (MO) O S8.10.3.10

    prc_11 : str | None
        PRC.11 - Effective Start Date (DTM) O S2.14.10.7

    prc_12 : str | None
        PRC.12 - Effective End Date (DTM) O S8.10.3.12

    prc_13 : str | None
        PRC.13 - Price Override Flag (IS) O S8.10.3.13 | 0268 - Override

    prc_14 : list[CWE] | None
        PRC.14 - Billing Category (CWE) O rep S8.10.3.14 | 0293 - Billing Category

    prc_15 : str | None
        PRC.15 - Chargeable Flag (ID) O S8.10.3.15 | 0136 - Yes/no indicator

    prc_16 : str | None
        PRC.16 - Active/Inactive Flag (ID) O S15.4.8.7 | 0183 - Active/Inactive

    prc_17 : MO | None
        PRC.17 - Cost (MO) O S8.10.3.17

    prc_18 : str | None
        PRC.18 - Charge on Indicator (IS) O S8.10.3.18 | 0269 - Charge On Indicator
    """

    segment_id = 'PRC'
    version = '2.6'

    prc_1: CWE = Field(
        validation_alias=AliasChoices(
            "prc_1",
            "primary_key_value_prc",
            "PRC.1",
        ),
        serialization_alias="PRC.1",
        title="Primary Key Value-PRC",
        description="R | Item #00982 | Table 0132 - Transaction Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    prc_2: Optional[List[CWE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_2",
            "facility_id_prc",
            "PRC.2",
        ),
        serialization_alias="PRC.2",
        title="Facility ID-PRC",
        description="O | Item #00995 | Table 0464 - Facility ID",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prc_3: Optional[List[CWE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_3",
            "department",
            "PRC.3",
        ),
        serialization_alias="PRC.3",
        title="Department",
        description="O | Item #00676 | Table 0184 - Department",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prc_4: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_4",
            "valid_patient_classes",
            "PRC.4",
        ),
        serialization_alias="PRC.4",
        title="Valid Patient Classes",
        description="O | Item #00967 | Table 0004 - Patient Class | LEN:1",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prc_5: Optional[List[CP]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_5",
            "price",
            "PRC.5",
        ),
        serialization_alias="PRC.5",
        title="Price",
        description="C | Item #00998",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CP', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prc_6: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_6",
            "formula",
            "PRC.6",
        ),
        serialization_alias="PRC.6",
        title="Formula",
        description="O | Item #00999 | LEN:200",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prc_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_7",
            "minimum_quantity",
            "PRC.7",
        ),
        serialization_alias="PRC.7",
        title="Minimum Quantity",
        description="O | Item #01000 | LEN:4",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_8",
            "maximum_quantity",
            "PRC.8",
        ),
        serialization_alias="PRC.8",
        title="Maximum Quantity",
        description="O | Item #01001 | LEN:4",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_9: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_9",
            "minimum_price",
            "PRC.9",
        ),
        serialization_alias="PRC.9",
        title="Minimum Price",
        description="O | Item #01002",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_10: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_10",
            "maximum_price",
            "PRC.10",
        ),
        serialization_alias="PRC.10",
        title="Maximum Price",
        description="O | Item #01003",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_11",
            "effective_start_date",
            "PRC.11",
        ),
        serialization_alias="PRC.11",
        title="Effective Start Date",
        description="O | Item #01004 | LEN:24",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_12",
            "effective_end_date",
            "PRC.12",
        ),
        serialization_alias="PRC.12",
        title="Effective End Date",
        description="O | Item #01005 | LEN:24",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_13",
            "price_override_flag",
            "PRC.13",
        ),
        serialization_alias="PRC.13",
        title="Price Override Flag",
        description="O | Item #01006 | Table 0268 - Override | LEN:1",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_14: Optional[List[CWE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_14",
            "billing_category",
            "PRC.14",
        ),
        serialization_alias="PRC.14",
        title="Billing Category",
        description="O | Item #01007 | Table 0293 - Billing Category",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    prc_15: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_15",
            "chargeable_flag",
            "PRC.15",
        ),
        serialization_alias="PRC.15",
        title="Chargeable Flag",
        description="O | Item #01008 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_16: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_16",
            "active_inactive_flag",
            "PRC.16",
        ),
        serialization_alias="PRC.16",
        title="Active/Inactive Flag",
        description="O | Item #00675 | Table 0183 - Active/Inactive | LEN:1",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_17: Optional[MO] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_17",
            "cost",
            "PRC.17",
        ),
        serialization_alias="PRC.17",
        title="Cost",
        description="O | Item #00989",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'MO', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    prc_18: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "prc_18",
            "charge_on_indicator",
            "PRC.18",
        ),
        serialization_alias="PRC.18",
        title="Charge on Indicator",
        description=(
            "O | Item #01009 | Table 0269 - Charge On Indicator | LEN:1"
        ),
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("prc_7", "prc_8", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    @field_validator("prc_11", "prc_12", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
