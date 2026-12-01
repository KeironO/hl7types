"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: PCR
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CQ import CQ
from ..datatypes.TS import TS


class PCR(HL7Segment):
    """Possible Causal Relationship (S7.11.3).

    Attributes
    ----------
    pcr_1 : CE
        PCR.1 - Implicated Product (CE) R S7.11.3.1

    pcr_2 : str | None
        PCR.2 - Generic Product (IS) O S7.11.3.2 | 0249 - Generic Product

    pcr_3 : CE | None
        PCR.3 - Product Class (CE) O S7.11.3.3

    pcr_4 : CQ | None
        PCR.4 - Total Duration Of Therapy (CQ) O S7.11.3.4

    pcr_5 : TS | None
        PCR.5 - Product Manufacture Date (TS) O S7.11.3.5

    pcr_6 : TS | None
        PCR.6 - Product Expiration Date (TS) O S7.11.3.6

    pcr_7 : TS | None
        PCR.7 - Product Implantation Date (TS) O S7.11.3.7

    pcr_8 : TS | None
        PCR.8 - Product Explantation Date (TS) O S7.11.3.8

    pcr_9 : str | None
        PCR.9 - Single Use Device (IS) O S7.11.3.9 | 0244 - Single Use Device

    pcr_10 : CE | None
        PCR.10 - Indication For Product Use (CE) O S7.11.3.10

    pcr_11 : str | None
        PCR.11 - Product Problem (IS) O S7.11.3.11 | 0245 - Product Problem

    pcr_12 : list[str] | None
        PCR.12 - Product Serial/Lot Number (ST) O rep S7.11.3.12

    pcr_13 : str | None
        PCR.13 - Product Available For Inspection (IS) O S7.11.3.13 | 0246 - Product Available for Inspection

    pcr_14 : CE | None
        PCR.14 - Product Evaluation Performed (CE) O S7.11.3.14

    pcr_15 : CE | None
        PCR.15 - Product Evaluation Status (CE) O S7.11.3.15 | 0247 - Start of Evaluation

    pcr_16 : CE | None
        PCR.16 - Product Evaluation Results (CE) O S7.11.3.16

    pcr_17 : str | None
        PCR.17 - Evaluated Product Source (ID) O S7.11.3.17 | 0248 - Product Source

    pcr_18 : TS | None
        PCR.18 - Date Product Returned To Manufacturer (TS) NA S7.11.3.18

    pcr_19 : str | None
        PCR.19 - Device Operator Qualifications (ID) O S7.11.3.19 | 0242 - Primary Observer's Qualification

    pcr_20 : str | None
        PCR.20 - Relatedness Assessment (ID) O S7.11.3.20 | 0250 - Relatedness Assessment

    pcr_21 : list[str] | None
        PCR.21 - Action Taken In Response To The Event (ID) O rep S7.11.3.21 | 0251 - Action Taken in Response to the Event

    pcr_22 : list[str] | None
        PCR.22 - Event Causality Observations (ID) O rep S7.11.3.22 | 0232 - Insurance Company Contact Reason

    pcr_23 : list[str] | None
        PCR.23 - Indirect Exposure Mechanism (ID) O rep S7.11.3.23 | 0253 - Indirect Exposure Mechanism
    """

    segment_id = 'PCR'
    version = '2.3'

    pcr_1: CE = Field(
        validation_alias=AliasChoices(
            "pcr_1",
            "implicated_product",
            "PCR.1",
        ),
        serialization_alias="PCR.1",
        title="Implicated Product",
        description="R | Item #01098",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pcr_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_2",
            "generic_product",
            "PCR.2",
        ),
        serialization_alias="PCR.2",
        title="Generic Product",
        description="O | Item #01099 | Table 0249 - Generic Product | LEN:1",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_3",
            "product_class",
            "PCR.3",
        ),
        serialization_alias="PCR.3",
        title="Product Class",
        description="O | Item #01100",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_4: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_4",
            "total_duration_of_therapy",
            "PCR.4",
        ),
        serialization_alias="PCR.4",
        title="Total Duration Of Therapy",
        description="O | Item #01101",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_5: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_5",
            "product_manufacture_date",
            "PCR.5",
        ),
        serialization_alias="PCR.5",
        title="Product Manufacture Date",
        description="O | Item #01102",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_6: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_6",
            "product_expiration_date",
            "PCR.6",
        ),
        serialization_alias="PCR.6",
        title="Product Expiration Date",
        description="O | Item #01103",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_7: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_7",
            "product_implantation_date",
            "PCR.7",
        ),
        serialization_alias="PCR.7",
        title="Product Implantation Date",
        description="O | Item #01104",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_8: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_8",
            "product_explantation_date",
            "PCR.8",
        ),
        serialization_alias="PCR.8",
        title="Product Explantation Date",
        description="O | Item #01105",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_9",
            "single_use_device",
            "PCR.9",
        ),
        serialization_alias="PCR.9",
        title="Single Use Device",
        description="O | Item #01106 | Table 0244 - Single Use Device | LEN:8",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_10: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_10",
            "indication_for_product_use",
            "PCR.10",
        ),
        serialization_alias="PCR.10",
        title="Indication For Product Use",
        description="O | Item #01107",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_11",
            "product_problem",
            "PCR.11",
        ),
        serialization_alias="PCR.11",
        title="Product Problem",
        description="O | Item #01108 | Table 0245 - Product Problem | LEN:8",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_12: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_12",
            "product_serial_lot_number",
            "PCR.12",
        ),
        serialization_alias="PCR.12",
        title="Product Serial/Lot Number",
        description="O | Item #01109 | LEN:30",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pcr_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_13",
            "product_available_for_inspection",
            "PCR.13",
        ),
        serialization_alias="PCR.13",
        title="Product Available For Inspection",
        description=(
            "O | Item #01110 | Table 0246 - Product Available for Inspection | "
            "LEN:1"
        ),
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_14: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_14",
            "product_evaluation_performed",
            "PCR.14",
        ),
        serialization_alias="PCR.14",
        title="Product Evaluation Performed",
        description="O | Item #01111",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_15: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_15",
            "product_evaluation_status",
            "PCR.15",
        ),
        serialization_alias="PCR.15",
        title="Product Evaluation Status",
        description="O | Item #01112 | Table 0247 - Start of Evaluation",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_16: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_16",
            "product_evaluation_results",
            "PCR.16",
        ),
        serialization_alias="PCR.16",
        title="Product Evaluation Results",
        description="O | Item #01113",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_17: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_17",
            "evaluated_product_source",
            "PCR.17",
        ),
        serialization_alias="PCR.17",
        title="Evaluated Product Source",
        description="O | Item #01114 | Table 0248 - Product Source | LEN:8",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_18: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_18",
            "date_product_returned_to_manufacturer",
            "PCR.18",
        ),
        serialization_alias="PCR.18",
        title="Date Product Returned To Manufacturer",
        description="NA | Item #01115",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_19: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_19",
            "device_operator_qualifications",
            "PCR.19",
        ),
        serialization_alias="PCR.19",
        title="Device Operator Qualifications",
        description=(
            "O | Item #01116 | Table 0242 - Primary Observer's Qualification | "
            "LEN:1"
        ),
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_20: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_20",
            "relatedness_assessment",
            "PCR.20",
        ),
        serialization_alias="PCR.20",
        title="Relatedness Assessment",
        description=(
            "O | Item #01117 | Table 0250 - Relatedness Assessment | LEN:8"
        ),
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pcr_21: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_21",
            "action_taken_in_response_to_the_event",
            "PCR.21",
        ),
        serialization_alias="PCR.21",
        title="Action Taken In Response To The Event",
        description=(
            "O | Item #01118 | Table 0251 - Action Taken in Response to the Event "
            "| LEN:2"
        ),
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pcr_22: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_22",
            "event_causality_observations",
            "PCR.22",
        ),
        serialization_alias="PCR.22",
        title="Event Causality Observations",
        description=(
            "O | Item #01119 | Table 0232 - Insurance Company Contact Reason | "
            "LEN:2"
        ),
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pcr_23: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pcr_23",
            "indirect_exposure_mechanism",
            "PCR.23",
        ),
        serialization_alias="PCR.23",
        title="Indirect Exposure Mechanism",
        description=(
            "O | Item #01120 | Table 0253 - Indirect Exposure Mechanism | LEN:2"
        ),
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
