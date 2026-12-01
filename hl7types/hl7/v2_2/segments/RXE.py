"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: RXE
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TQ import TQ
from ..datatypes.TS import TS

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class RXE(HL7Segment):
    """PHARMACY ENCODED ORDER (S4.8.7).

    Attributes
    ----------
    rxe_1 : list[TQ] | None
        RXE.1 - Quantity / timing (TQ) NA rep S4.8.12.3

    rxe_2 : CE
        RXE.2 - Give Code (CE) R S4.8.12.4

    rxe_3 : str
        RXE.3 - Give Amount - Minimum (NM) R S4.8.12.5

    rxe_4 : str | None
        RXE.4 - Give Amount - Maximum (NM) NA S4.8.12.6

    rxe_5 : CE
        RXE.5 - Give Units (CE) R S4.8.12.7

    rxe_6 : CE | None
        RXE.6 - Give Dosage Form (CE) NA S4.8.12.8

    rxe_7 : list[CE] | None
        RXE.7 - Provider's Administration Instructions (CE) NA rep S4.8.7.7

    rxe_8 : str | None
        RXE.8 - Deliver-to location (CM) C S4.8.12.11

    rxe_9 : str | None
        RXE.9 - Substitution Status (ID) NA S4.8.12.10 | 0167 - SUBSTITUTION STATUS

    rxe_10 : str | None
        RXE.10 - Dispense Amount (NM) C S4.8.7.10

    rxe_11 : CE | None
        RXE.11 - Dispense Units (CE) C S4.8.7.11

    rxe_12 : str | None
        RXE.12 - Number of Refills (NM) NA S4.8.7.12

    rxe_13 : str | None
        RXE.13 - Ordering Provider's DEA Number (CN) C S4.8.7.13

    rxe_14 : str | None
        RXE.14 - Pharmacist Verifier ID (CN) C S4.8.7.14

    rxe_15 : str
        RXE.15 - Prescription Number (ST) R S4.8.10.7

    rxe_16 : str | None
        RXE.16 - Number of Refills Remaining (NM) C S4.8.10.8

    rxe_17 : str | None
        RXE.17 - Number of refills / doses dispensed (NM) C S4.8.7.17

    rxe_18 : TS | None
        RXE.18 - Date / time of most recent refill or dose dispensed (TS) C S4.8.10.12

    rxe_19 : str | None
        RXE.19 - Total Daily Dose (CQ) NA S4.8.7.19

    rxe_20 : str | None
        RXE.20 - Needs Human Review (ID) NA S4.8.12.12

    rxe_21 : CE | None
        RXE.21 - Pharmacy Special Dispensing Instructions (CE) NA S4.8.10.15

    rxe_22 : str | None
        RXE.22 - Give Per (Time Unit) (ST) C S4.8.12.14

    rxe_23 : CE | None
        RXE.23 - Give Rate Amount (CE) NA S4.8.12.15

    rxe_24 : CE | None
        RXE.24 - Give Rate Units (CE) NA S4.8.12.16
    """

    segment_id = 'RXE'
    version = '2.2'

    rxe_1: Optional[List[TQ]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_1",
            "quantity_timing",
            "RXE.1",
        ),
        serialization_alias="RXE.1",
        title="Quantity / timing",
        description="NA | Item #00221",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'TQ', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxe_2: CE = Field(
        validation_alias=AliasChoices(
            "rxe_2",
            "give_code",
            "RXE.2",
        ),
        serialization_alias="RXE.2",
        title="Give Code",
        description="R | Item #00317",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxe_3: str = Field(
        validation_alias=AliasChoices(
            "rxe_3",
            "give_amount_minimum",
            "RXE.3",
        ),
        serialization_alias="RXE.3",
        title="Give Amount - Minimum",
        description="R | Item #00318 | LEN:20",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxe_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_4",
            "give_amount_maximum",
            "RXE.4",
        ),
        serialization_alias="RXE.4",
        title="Give Amount - Maximum",
        description="NA | Item #00319 | LEN:20",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_5: CE = Field(
        validation_alias=AliasChoices(
            "rxe_5",
            "give_units",
            "RXE.5",
        ),
        serialization_alias="RXE.5",
        title="Give Units",
        description="R | Item #00320",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxe_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_6",
            "give_dosage_form",
            "RXE.6",
        ),
        serialization_alias="RXE.6",
        title="Give Dosage Form",
        description="NA | Item #00321",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_7: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_7",
            "provider_s_administration_instructions",
            "RXE.7",
        ),
        serialization_alias="RXE.7",
        title="Provider's Administration Instructions",
        description="NA | Item #00298",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxe_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_8",
            "deliver_to_location",
            "RXE.8",
        ),
        serialization_alias="RXE.8",
        title="Deliver-to location",
        description="C | Item #00299",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_9",
            "substitution_status",
            "RXE.9",
        ),
        serialization_alias="RXE.9",
        title="Substitution Status",
        description=(
            "NA | Item #00322 | Table 0167 - SUBSTITUTION STATUS | LEN:1"
        ),
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_10",
            "dispense_amount",
            "RXE.10",
        ),
        serialization_alias="RXE.10",
        title="Dispense Amount",
        description="C | Item #00323 | LEN:20",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_11: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_11",
            "dispense_units",
            "RXE.11",
        ),
        serialization_alias="RXE.11",
        title="Dispense Units",
        description="C | Item #00324",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_12",
            "number_of_refills",
            "RXE.12",
        ),
        serialization_alias="RXE.12",
        title="Number of Refills",
        description="NA | Item #00304 | LEN:3",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_13",
            "ordering_provider_s_dea_number",
            "RXE.13",
        ),
        serialization_alias="RXE.13",
        title="Ordering Provider's DEA Number",
        description="C | Item #00305",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'CN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_14: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_14",
            "pharmacist_verifier_id",
            "RXE.14",
        ),
        serialization_alias="RXE.14",
        title="Pharmacist Verifier ID",
        description="C | Item #00306",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'CN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_15: str = Field(
        validation_alias=AliasChoices(
            "rxe_15",
            "prescription_number",
            "RXE.15",
        ),
        serialization_alias="RXE.15",
        title="Prescription Number",
        description="R | Item #00325 | LEN:20",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxe_16: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_16",
            "number_of_refills_remaining",
            "RXE.16",
        ),
        serialization_alias="RXE.16",
        title="Number of Refills Remaining",
        description="C | Item #00326 | LEN:20",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_17: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_17",
            "number_of_refills_doses_dispensed",
            "RXE.17",
        ),
        serialization_alias="RXE.17",
        title="Number of refills / doses dispensed",
        description="C | Item #00327 | LEN:20",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_18: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_18",
            "date_time_of_most_recent_refill_or_dose_dispensed",
            "RXE.18",
        ),
        serialization_alias="RXE.18",
        title="Date / time of most recent refill or dose dispensed",
        description="C | Item #00328",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_19: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_19",
            "total_daily_dose",
            "RXE.19",
        ),
        serialization_alias="RXE.19",
        title="Total Daily Dose",
        description="NA | Item #00329",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_20: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_20",
            "needs_human_review",
            "RXE.20",
        ),
        serialization_alias="RXE.20",
        title="Needs Human Review",
        description="NA | Item #00307 | LEN:1",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_21: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_21",
            "pharmacy_special_dispensing_instructions",
            "RXE.21",
        ),
        serialization_alias="RXE.21",
        title="Pharmacy Special Dispensing Instructions",
        description="NA | Item #00330",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_22: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_22",
            "give_per_time_unit",
            "RXE.22",
        ),
        serialization_alias="RXE.22",
        title="Give Per (Time Unit)",
        description="C | Item #00331 | LEN:20",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_23: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_23",
            "give_rate_amount",
            "RXE.23",
        ),
        serialization_alias="RXE.23",
        title="Give Rate Amount",
        description="NA | Item #00332",
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxe_24: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxe_24",
            "give_rate_units",
            "RXE.24",
        ),
        serialization_alias="RXE.24",
        title="Give Rate Units",
        description="NA | Item #00333",
        json_schema_extra={"hl7_position": 24, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("rxe_3", "rxe_4", "rxe_10", "rxe_12", "rxe_16", "rxe_17", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
