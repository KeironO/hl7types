"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: BPX
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.CNE import CNE
from ..datatypes.CWE import CWE
from ..datatypes.EI import EI
from ..datatypes.PL import PL
from ..datatypes.XAD import XAD
from ..datatypes.XCN import XCN
from ..datatypes.XON import XON

_RE_SI = re.compile(r'\d*')
_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class BPX(HL7Segment):
    """Blood product dispense status (S4.21.2).

    Attributes
    ----------
    bpx_1 : str
        BPX.1 - Set ID - BPX (SI) R S4.21.2.1

    bpx_2 : CWE
        BPX.2 - BP Dispense Status (CWE) R S4.21.2.2 | 0510 - Blood Product Dispense Status

    bpx_3 : str
        BPX.3 - BP Status (ID) R S4.21.2.3 | 0511 - BP Observation Status Codes Interpretation

    bpx_4 : str
        BPX.4 - BP Date/Time of Status (DTM) R S4.21.2.4

    bpx_5 : EI | None
        BPX.5 - BC Donation ID (EI) C S4.21.2.5

    bpx_6 : CNE | None
        BPX.6 - BC Component (CNE) C S4.21.2.6 | 9999 - no table for CE

    bpx_7 : CNE | None
        BPX.7 - BC Donation Type / Intended Use (CNE) O S4.21.2.7 | 9999 - no table for CE

    bpx_8 : CWE | None
        BPX.8 - CP Commercial Product (CWE) C S4.21.2.8 | 0512 - Commercial Product

    bpx_9 : XON | None
        BPX.9 - CP Manufacturer (XON) C S4.21.2.9

    bpx_10 : EI | None
        BPX.10 - CP Lot Number (EI) C S4.21.2.10

    bpx_11 : CNE | None
        BPX.11 - BP Blood Group (CNE) O S4.21.2.11 | 9999 - no table for CE

    bpx_12 : list[CNE] | None
        BPX.12 - BC Special Testing (CNE) O rep S4.21.2.12 | 9999 - no table for CE

    bpx_13 : str | None
        BPX.13 - BP Expiration Date/Time (DTM) O S4.21.2.13

    bpx_14 : str
        BPX.14 - BP Quantity (NM) R S4.21.2.14

    bpx_15 : str | None
        BPX.15 - BP Amount (NM) O S4.21.2.15

    bpx_16 : CWE | None
        BPX.16 - BP Units (CWE) O S4.21.2.16 | 9999 - no table for CE

    bpx_17 : EI | None
        BPX.17 - BP Unique ID (EI) O S4.21.2.17

    bpx_18 : PL | None
        BPX.18 - BP Actual Dispensed To Location (PL) O S4.21.2.18

    bpx_19 : XAD | None
        BPX.19 - BP Actual Dispensed To Address (XAD) O S4.21.2.19

    bpx_20 : XCN | None
        BPX.20 - BP Dispensed to Receiver (XCN) O S4.21.2.20

    bpx_21 : XCN | None
        BPX.21 - BP Dispensing Individual (XCN) O S4.21.2.21
    """

    segment_id = 'BPX'
    version = '2.6'

    bpx_1: str = Field(
        validation_alias=AliasChoices(
            "bpx_1",
            "set_id_bpx",
            "BPX.1",
        ),
        serialization_alias="BPX.1",
        title="Set ID - BPX",
        description="R | Item #01714 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    bpx_2: CWE = Field(
        validation_alias=AliasChoices(
            "bpx_2",
            "bp_dispense_status",
            "BPX.2",
        ),
        serialization_alias="BPX.2",
        title="BP Dispense Status",
        description=(
            "R | Item #01715 | Table 0510 - Blood Product Dispense Status"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    bpx_3: str = Field(
        validation_alias=AliasChoices(
            "bpx_3",
            "bp_status",
            "BPX.3",
        ),
        serialization_alias="BPX.3",
        title="BP Status",
        description=(
            "R | Item #01716 | Table 0511 - BP Observation Status Codes "
            "Interpretation | LEN:1"
        ),
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    bpx_4: str = Field(
        validation_alias=AliasChoices(
            "bpx_4",
            "bp_date_time_of_status",
            "BPX.4",
        ),
        serialization_alias="BPX.4",
        title="BP Date/Time of Status",
        description="R | Item #01717 | LEN:24",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'DTM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    bpx_5: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_5",
            "bc_donation_id",
            "BPX.5",
        ),
        serialization_alias="BPX.5",
        title="BC Donation ID",
        description="C | Item #01718",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_6: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_6",
            "bc_component",
            "BPX.6",
        ),
        serialization_alias="BPX.6",
        title="BC Component",
        description="C | Item #01719 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_7: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_7",
            "bc_donation_type_intended_use",
            "BPX.7",
        ),
        serialization_alias="BPX.7",
        title="BC Donation Type / Intended Use",
        description="O | Item #01720 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_8: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_8",
            "cp_commercial_product",
            "BPX.8",
        ),
        serialization_alias="BPX.8",
        title="CP Commercial Product",
        description="C | Item #01721 | Table 0512 - Commercial Product",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_9: Optional[XON] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_9",
            "cp_manufacturer",
            "BPX.9",
        ),
        serialization_alias="BPX.9",
        title="CP Manufacturer",
        description="C | Item #01722",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'XON', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_10: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_10",
            "cp_lot_number",
            "BPX.10",
        ),
        serialization_alias="BPX.10",
        title="CP Lot Number",
        description="C | Item #01723",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_11: Optional[CNE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_11",
            "bp_blood_group",
            "BPX.11",
        ),
        serialization_alias="BPX.11",
        title="BP Blood Group",
        description="O | Item #01724 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_12: Optional[List[CNE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_12",
            "bc_special_testing",
            "BPX.12",
        ),
        serialization_alias="BPX.12",
        title="BC Special Testing",
        description="O | Item #01725 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'CNE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    bpx_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_13",
            "bp_expiration_date_time",
            "BPX.13",
        ),
        serialization_alias="BPX.13",
        title="BP Expiration Date/Time",
        description="O | Item #01726 | LEN:24",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_14: str = Field(
        validation_alias=AliasChoices(
            "bpx_14",
            "bp_quantity",
            "BPX.14",
        ),
        serialization_alias="BPX.14",
        title="BP Quantity",
        description="R | Item #01727 | LEN:5",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    bpx_15: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_15",
            "bp_amount",
            "BPX.15",
        ),
        serialization_alias="BPX.15",
        title="BP Amount",
        description="O | Item #01728 | LEN:5",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_16: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_16",
            "bp_units",
            "BPX.16",
        ),
        serialization_alias="BPX.16",
        title="BP Units",
        description="O | Item #01729 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_17: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_17",
            "bp_unique_id",
            "BPX.17",
        ),
        serialization_alias="BPX.17",
        title="BP Unique ID",
        description="O | Item #01730",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_18: Optional[PL] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_18",
            "bp_actual_dispensed_to_location",
            "BPX.18",
        ),
        serialization_alias="BPX.18",
        title="BP Actual Dispensed To Location",
        description="O | Item #01731",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'PL', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_19: Optional[XAD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_19",
            "bp_actual_dispensed_to_address",
            "BPX.19",
        ),
        serialization_alias="BPX.19",
        title="BP Actual Dispensed To Address",
        description="O | Item #01732",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_20: Optional[XCN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_20",
            "bp_dispensed_to_receiver",
            "BPX.20",
        ),
        serialization_alias="BPX.20",
        title="BP Dispensed to Receiver",
        description="O | Item #01733",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    bpx_21: Optional[XCN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "bpx_21",
            "bp_dispensing_individual",
            "BPX.21",
        ),
        serialization_alias="BPX.21",
        title="BP Dispensing Individual",
        description="O | Item #01734",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("bpx_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    @field_validator("bpx_4", "bpx_13", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    @field_validator("bpx_14", "bpx_15", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
