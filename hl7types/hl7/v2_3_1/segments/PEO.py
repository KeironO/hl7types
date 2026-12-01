"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PEO
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.TS import TS
from ..datatypes.XAD import XAD
from ..datatypes.XPN import XPN
from ..datatypes.XTN import XTN


class PEO(HL7Segment):
    """PEO - product experience observation segment (S7.11.2).

    Attributes
    ----------
    peo_1 : list[CE] | None
        PEO.1 - Event Identifiers Used (CE) O rep S7.11.2.1

    peo_2 : list[CE] | None
        PEO.2 - Event Symptom/Diagnosis Code (CE) O rep S7.11.2.2

    peo_3 : TS
        PEO.3 - Event Onset Date/Time (TS) R S7.11.2.3

    peo_4 : TS | None
        PEO.4 - Event Exacerbation Date/Time (TS) O S7.11.2.4

    peo_5 : TS | None
        PEO.5 - Event Improved Date/Time (TS) O S7.11.2.5

    peo_6 : TS | None
        PEO.6 - Event Ended Data/Time (TS) O S7.11.2.6

    peo_7 : list[XAD] | None
        PEO.7 - Event Location Occurred Address (XAD) O rep S7.11.2.7

    peo_8 : list[str] | None
        PEO.8 - Event Qualification (ID) O rep S7.11.2.8 | 0237 - Event qualification

    peo_9 : str | None
        PEO.9 - Event Serious (ID) O S7.11.2.9 | 0238 - Event seriousness

    peo_10 : str | None
        PEO.10 - Event Expected (ID) O S7.11.2.10 | 0239 - Event expected

    peo_11 : list[str] | None
        PEO.11 - Event Outcome (ID) O rep S7.11.2.11 | 0240 - Event consequence

    peo_12 : str | None
        PEO.12 - Patient Outcome (ID) O S7.11.2.12 | 0241 - Patient outcome

    peo_13 : list[str] | None
        PEO.13 - Event Description From Others (FT) O rep S7.11.2.13

    peo_14 : list[str] | None
        PEO.14 - Event From Original Reporter (FT) O rep S7.11.2.14

    peo_15 : list[str] | None
        PEO.15 - Event Description From Patient (FT) O rep S7.11.2.15

    peo_16 : list[str] | None
        PEO.16 - Event Description From Practitioner (FT) O rep S7.11.2.16

    peo_17 : list[str] | None
        PEO.17 - Event Description From Autopsy (FT) O rep S7.11.2.17

    peo_18 : list[CE] | None
        PEO.18 - Cause Of Death (CE) O rep S7.11.2.18

    peo_19 : list[XPN] | None
        PEO.19 - Primary Observer Name (XPN) O rep S7.11.2.19

    peo_20 : list[XAD] | None
        PEO.20 - Primary Observer Address (XAD) O rep S7.11.2.20

    peo_21 : list[XTN] | None
        PEO.21 - Primary Observer Telephone (XTN) O rep S7.11.2.21

    peo_22 : str | None
        PEO.22 - Primary Observer’s Qualification (ID) O S7.11.2.22 | 0242 - Primary observer’s qualification

    peo_23 : str | None
        PEO.23 - Confirmation Provided By (ID) O S7.11.2.23 | 0242 - Primary observer’s qualification

    peo_24 : TS | None
        PEO.24 - Primary Observer Aware Date/Time (TS) O S7.11.2.24

    peo_25 : str | None
        PEO.25 - Primary Observer’s identity May Be Divulged (ID) O S7.11.2.25 | 0243 - Identity may be divulged
    """

    segment_id = 'PEO'
    version = '2.3.1'

    peo_1: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_1",
            "event_identifiers_used",
            "PEO.1",
        ),
        serialization_alias="PEO.1",
        title="Event Identifiers Used",
        description="O | Item #01073",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_2: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_2",
            "event_symptom_diagnosis_code",
            "PEO.2",
        ),
        serialization_alias="PEO.2",
        title="Event Symptom/Diagnosis Code",
        description="O | Item #01074",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_3: TS = Field(
        validation_alias=AliasChoices(
            "peo_3",
            "event_onset_date_time",
            "PEO.3",
        ),
        serialization_alias="PEO.3",
        title="Event Onset Date/Time",
        description="R | Item #01075",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TS', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    peo_4: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_4",
            "event_exacerbation_date_time",
            "PEO.4",
        ),
        serialization_alias="PEO.4",
        title="Event Exacerbation Date/Time",
        description="O | Item #01076",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_5: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_5",
            "event_improved_date_time",
            "PEO.5",
        ),
        serialization_alias="PEO.5",
        title="Event Improved Date/Time",
        description="O | Item #01077",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_6: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_6",
            "event_ended_data_time",
            "PEO.6",
        ),
        serialization_alias="PEO.6",
        title="Event Ended Data/Time",
        description="O | Item #01078",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_7: Optional[List[XAD]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_7",
            "event_location_occurred_address",
            "PEO.7",
        ),
        serialization_alias="PEO.7",
        title="Event Location Occurred Address",
        description="O | Item #01079",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_8: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_8",
            "event_qualification",
            "PEO.8",
        ),
        serialization_alias="PEO.8",
        title="Event Qualification",
        description=(
            "O | Item #01080 | Table 0237 - Event qualification | LEN:1"
        ),
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_9",
            "event_serious",
            "PEO.9",
        ),
        serialization_alias="PEO.9",
        title="Event Serious",
        description="O | Item #01081 | Table 0238 - Event seriousness | LEN:1",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_10",
            "event_expected",
            "PEO.10",
        ),
        serialization_alias="PEO.10",
        title="Event Expected",
        description="O | Item #01082 | Table 0239 - Event expected | LEN:1",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_11: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_11",
            "event_outcome",
            "PEO.11",
        ),
        serialization_alias="PEO.11",
        title="Event Outcome",
        description="O | Item #01083 | Table 0240 - Event consequence | LEN:1",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_12",
            "patient_outcome",
            "PEO.12",
        ),
        serialization_alias="PEO.12",
        title="Patient Outcome",
        description="O | Item #01084 | Table 0241 - Patient outcome | LEN:1",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_13: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_13",
            "event_description_from_others",
            "PEO.13",
        ),
        serialization_alias="PEO.13",
        title="Event Description From Others",
        description="O | Item #01085",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_14: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_14",
            "event_from_original_reporter",
            "PEO.14",
        ),
        serialization_alias="PEO.14",
        title="Event From Original Reporter",
        description="O | Item #01086",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_15: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_15",
            "event_description_from_patient",
            "PEO.15",
        ),
        serialization_alias="PEO.15",
        title="Event Description From Patient",
        description="O | Item #01087",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_16: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_16",
            "event_description_from_practitioner",
            "PEO.16",
        ),
        serialization_alias="PEO.16",
        title="Event Description From Practitioner",
        description="O | Item #01088",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_17: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_17",
            "event_description_from_autopsy",
            "PEO.17",
        ),
        serialization_alias="PEO.17",
        title="Event Description From Autopsy",
        description="O | Item #01089",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'FT', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_18: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_18",
            "cause_of_death",
            "PEO.18",
        ),
        serialization_alias="PEO.18",
        title="Cause Of Death",
        description="O | Item #01090",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_19: Optional[List[XPN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_19",
            "primary_observer_name",
            "PEO.19",
        ),
        serialization_alias="PEO.19",
        title="Primary Observer Name",
        description="O | Item #01091",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'XPN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_20: Optional[List[XAD]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_20",
            "primary_observer_address",
            "PEO.20",
        ),
        serialization_alias="PEO.20",
        title="Primary Observer Address",
        description="O | Item #01092",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'XAD', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_21: Optional[List[XTN]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_21",
            "primary_observer_telephone",
            "PEO.21",
        ),
        serialization_alias="PEO.21",
        title="Primary Observer Telephone",
        description="O | Item #01093",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'XTN', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    peo_22: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_22",
            "primary_observer_s_qualification",
            "PEO.22",
        ),
        serialization_alias="PEO.22",
        title="Primary Observer’s Qualification",
        description=(
            "O | Item #01094 | Table 0242 - Primary observer’s qualification | "
            "LEN:1"
        ),
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_23: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_23",
            "confirmation_provided_by",
            "PEO.23",
        ),
        serialization_alias="PEO.23",
        title="Confirmation Provided By",
        description=(
            "O | Item #01095 | Table 0242 - Primary observer’s qualification | "
            "LEN:1"
        ),
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_24: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_24",
            "primary_observer_aware_date_time",
            "PEO.24",
        ),
        serialization_alias="PEO.24",
        title="Primary Observer Aware Date/Time",
        description="O | Item #01096",
        json_schema_extra={"hl7_position": 24, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    peo_25: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "peo_25",
            "primary_observer_s_identity_may_be_divulged",
            "PEO.25",
        ),
        serialization_alias="PEO.25",
        title="Primary Observer’s identity May Be Divulged",
        description=(
            "O | Item #01097 | Table 0243 - Identity may be divulged | LEN:1"
        ),
        json_schema_extra={"hl7_position": 25, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
