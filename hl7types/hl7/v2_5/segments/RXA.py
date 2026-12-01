"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5
Class: RXA
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CWE import CWE
from ..datatypes.LA2 import LA2
from ..datatypes.TS import TS
from ..datatypes.XCN import XCN

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class RXA(HL7Segment):
    """Pharmacy/Treatment Administration (S4.14.7).

    Attributes
    ----------
    rxa_1 : str
        RXA.1 - Give Sub-ID Counter (NM) R S4.14.6.1

    rxa_2 : str
        RXA.2 - Administration Sub-ID Counter (NM) R S4.14.7.2

    rxa_3 : TS
        RXA.3 - Date/Time Start of Administration (TS) R S4.14.7.3

    rxa_4 : TS
        RXA.4 - Date/Time End of Administration (TS) R S4.14.7.4

    rxa_5 : CE
        RXA.5 - Administered Code (CE) R S4.14.7.5 | 0292 - Vaccines administered

    rxa_6 : str
        RXA.6 - Administered Amount (NM) R S4.14.7.6

    rxa_7 : CE | None
        RXA.7 - Administered Units (CE) C S4.14.7.7

    rxa_8 : CE | None
        RXA.8 - Administered Dosage Form (CE) O S4.14.7.8

    rxa_9 : list[CE] | None
        RXA.9 - Administration Notes (CE) O rep S4.14.6.9

    rxa_10 : list[XCN] | None
        RXA.10 - Administering Provider (XCN) O rep S4.14.7.10

    rxa_11 : LA2 | None
        RXA.11 - Administered-at Location (LA2) C S4.14.7.11

    rxa_12 : str | None
        RXA.12 - Administered Per (Time Unit) (ST) C S4.14.7.12

    rxa_13 : str | None
        RXA.13 - Administered Strength (NM) O S4.14.7.13

    rxa_14 : CE | None
        RXA.14 - Administered Strength Units (CE) O S4.14.7.14

    rxa_15 : list[str] | None
        RXA.15 - Substance Lot Number (ST) O rep S4.14.5.18

    rxa_16 : list[TS] | None
        RXA.16 - Substance Expiration Date (TS) O rep S4.14.5.19

    rxa_17 : list[CE] | None
        RXA.17 - Substance Manufacturer Name (CE) O rep S4.14.5.20 | 0227 - Manufacturers of Vaccines (code=MVX)

    rxa_18 : list[CE] | None
        RXA.18 - Substance/Treatment Refusal Reason (CE) O rep S4.14.7.18

    rxa_19 : list[CE] | None
        RXA.19 - Indication (CE) O rep S4.14.1.20

    rxa_20 : str | None
        RXA.20 - Completion Status (ID) O S4.14.7.20 | 0322 - Completion Status for valid values.

    rxa_21 : str | None
        RXA.21 - Action Code - RXA (ID) O S4.14.7.21 | 0323 - Action Code

    rxa_22 : TS | None
        RXA.22 - System Entry Date/Time (TS) O S4.14.7.22

    rxa_23 : str | None
        RXA.23 - Administered Drug Strength Volume (NM) O S4.14.7.23

    rxa_24 : CWE | None
        RXA.24 - Administered Drug Strength Volume Units (CWE) O S4.14.7.24

    rxa_25 : CWE | None
        RXA.25 - Administered Barcode Identifier (CWE) O S4.14.7.25

    rxa_26 : str | None
        RXA.26 - Pharmacy Order Type (ID) O S4.14.7.26 | 0480 - Pharmacy Order Types
    """

    segment_id = 'RXA'
    version = '2.5'

    rxa_1: str = Field(
        validation_alias=AliasChoices(
            "rxa_1",
            "give_sub_id_counter",
            "RXA.1",
        ),
        serialization_alias="RXA.1",
        title="Give Sub-ID Counter",
        description="R | Item #00342 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxa_2: str = Field(
        validation_alias=AliasChoices(
            "rxa_2",
            "administration_sub_id_counter",
            "RXA.2",
        ),
        serialization_alias="RXA.2",
        title="Administration Sub-ID Counter",
        description="R | Item #00344 | LEN:4",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxa_3: TS = Field(
        validation_alias=AliasChoices(
            "rxa_3",
            "date_time_start_of_administration",
            "RXA.3",
        ),
        serialization_alias="RXA.3",
        title="Date/Time Start of Administration",
        description="R | Item #00345",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxa_4: TS = Field(
        validation_alias=AliasChoices(
            "rxa_4",
            "date_time_end_of_administration",
            "RXA.4",
        ),
        serialization_alias="RXA.4",
        title="Date/Time End of Administration",
        description="R | Item #00346",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'TS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxa_5: CE = Field(
        validation_alias=AliasChoices(
            "rxa_5",
            "administered_code",
            "RXA.5",
        ),
        serialization_alias="RXA.5",
        title="Administered Code",
        description="R | Item #00347 | Table 0292 - Vaccines administered",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxa_6: str = Field(
        validation_alias=AliasChoices(
            "rxa_6",
            "administered_amount",
            "RXA.6",
        ),
        serialization_alias="RXA.6",
        title="Administered Amount",
        description="R | Item #00348 | LEN:20",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxa_7: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_7",
            "administered_units",
            "RXA.7",
        ),
        serialization_alias="RXA.7",
        title="Administered Units",
        description="C | Item #00349",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_8: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_8",
            "administered_dosage_form",
            "RXA.8",
        ),
        serialization_alias="RXA.8",
        title="Administered Dosage Form",
        description="O | Item #00350",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_9: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_9",
            "administration_notes",
            "RXA.9",
        ),
        serialization_alias="RXA.9",
        title="Administration Notes",
        description="O | Item #00351",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxa_10: Optional[List[XCN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_10",
            "administering_provider",
            "RXA.10",
        ),
        serialization_alias="RXA.10",
        title="Administering Provider",
        description="O | Item #00352",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxa_11: Optional[LA2] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_11",
            "administered_at_location",
            "RXA.11",
        ),
        serialization_alias="RXA.11",
        title="Administered-at Location",
        description="C | Item #00353",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'LA2', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_12",
            "administered_per_time_unit",
            "RXA.12",
        ),
        serialization_alias="RXA.12",
        title="Administered Per (Time Unit)",
        description="C | Item #00354 | LEN:20",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_13",
            "administered_strength",
            "RXA.13",
        ),
        serialization_alias="RXA.13",
        title="Administered Strength",
        description="O | Item #01134 | LEN:20",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_14: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_14",
            "administered_strength_units",
            "RXA.14",
        ),
        serialization_alias="RXA.14",
        title="Administered Strength Units",
        description="O | Item #01135",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_15: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_15",
            "substance_lot_number",
            "RXA.15",
        ),
        serialization_alias="RXA.15",
        title="Substance Lot Number",
        description="O | Item #01129 | LEN:20",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxa_16: Optional[List[TS]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_16",
            "substance_expiration_date",
            "RXA.16",
        ),
        serialization_alias="RXA.16",
        title="Substance Expiration Date",
        description="O | Item #01130",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxa_17: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_17",
            "substance_manufacturer_name",
            "RXA.17",
        ),
        serialization_alias="RXA.17",
        title="Substance Manufacturer Name",
        description=(
            "O | Item #01131 | Table 0227 - Manufacturers of Vaccines (code=MVX)"
        ),
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxa_18: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_18",
            "substance_treatment_refusal_reason",
            "RXA.18",
        ),
        serialization_alias="RXA.18",
        title="Substance/Treatment Refusal Reason",
        description="O | Item #01136",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxa_19: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_19",
            "indication",
            "RXA.19",
        ),
        serialization_alias="RXA.19",
        title="Indication",
        description="O | Item #01123",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxa_20: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_20",
            "completion_status",
            "RXA.20",
        ),
        serialization_alias="RXA.20",
        title="Completion Status",
        description=(
            "O | Item #01223 | Table 0322 - Completion Status for valid values. | "
            "LEN:2"
        ),
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_21: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_21",
            "action_code_rxa",
            "RXA.21",
        ),
        serialization_alias="RXA.21",
        title="Action Code - RXA",
        description="O | Item #01224 | Table 0323 - Action Code | LEN:2",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_22: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_22",
            "system_entry_date_time",
            "RXA.22",
        ),
        serialization_alias="RXA.22",
        title="System Entry Date/Time",
        description="O | Item #01225",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_23: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_23",
            "administered_drug_strength_volume",
            "RXA.23",
        ),
        serialization_alias="RXA.23",
        title="Administered Drug Strength Volume",
        description="O | Item #01696 | LEN:5",
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_24: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_24",
            "administered_drug_strength_volume_units",
            "RXA.24",
        ),
        serialization_alias="RXA.24",
        title="Administered Drug Strength Volume Units",
        description="O | Item #01697",
        json_schema_extra={"hl7_position": 24, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_25: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_25",
            "administered_barcode_identifier",
            "RXA.25",
        ),
        serialization_alias="RXA.25",
        title="Administered Barcode Identifier",
        description="O | Item #01698",
        json_schema_extra={"hl7_position": 25, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxa_26: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxa_26",
            "pharmacy_order_type",
            "RXA.26",
        ),
        serialization_alias="RXA.26",
        title="Pharmacy Order Type",
        description=(
            "O | Item #01699 | Table 0480 - Pharmacy Order Types | LEN:1"
        ),
        json_schema_extra={"hl7_position": 26, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("rxa_1", "rxa_2", "rxa_6", "rxa_13", "rxa_23", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
