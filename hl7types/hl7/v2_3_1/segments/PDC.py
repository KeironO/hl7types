"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PDC
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CQ import CQ
from ..datatypes.TS import TS
from ..datatypes.XON import XON


class PDC(HL7Segment):
    """PDC - product detail country segment (S7.11.5).

    Attributes
    ----------
    pdc_1 : list[XON]
        PDC.1 - Manufacturer/Distributor (XON) R rep S7.11.5.1

    pdc_2 : CE
        PDC.2 - Country (CE) R S7.11.5.2

    pdc_3 : str
        PDC.3 - Brand Name (ST) R S7.11.5.3

    pdc_4 : str | None
        PDC.4 - Device Family Name (ST) O S7.11.5.4

    pdc_5 : CE | None
        PDC.5 - Generic Name (CE) O S7.11.5.5

    pdc_6 : list[str] | None
        PDC.6 - Model Identifier (ST) O rep S7.11.5.6

    pdc_7 : str | None
        PDC.7 - Catalogue Identifier (ST) O S7.11.5.7

    pdc_8 : list[str] | None
        PDC.8 - Other Identifier (ST) O rep S7.11.5.8

    pdc_9 : CE | None
        PDC.9 - Product Code (CE) O S7.11.5.9

    pdc_10 : str | None
        PDC.10 - Marketing Basis (ID) O S7.11.5.10 | 0330 - Marketing basis

    pdc_11 : str | None
        PDC.11 - Marketing Approval ID (ST) O S7.11.5.11

    pdc_12 : CQ | None
        PDC.12 - Labeled Shelf Life (CQ) O S7.11.5.12

    pdc_13 : CQ | None
        PDC.13 - Expected Shelf Life (CQ) O S7.11.5.13

    pdc_14 : TS | None
        PDC.14 - Date First Marketed (TS) O S7.11.5.14

    pdc_15 : TS | None
        PDC.15 - Date Last Marketed (TS) O S7.11.5.15
    """

    segment_id = 'PDC'
    version = '2.3.1'

    pdc_1: List[XON] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "pdc_1",
            "manufacturer_distributor",
            "PDC.1",
        ),
        serialization_alias="PDC.1",
        title="Manufacturer/Distributor",
        description="R | Item #01247",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'XON', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    pdc_2: CE = Field(
        validation_alias=AliasChoices(
            "pdc_2",
            "country",
            "PDC.2",
        ),
        serialization_alias="PDC.2",
        title="Country",
        description="R | Item #01248",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pdc_3: str = Field(
        validation_alias=AliasChoices(
            "pdc_3",
            "brand_name",
            "PDC.3",
        ),
        serialization_alias="PDC.3",
        title="Brand Name",
        description="R | Item #01249 | LEN:60",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pdc_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_4",
            "device_family_name",
            "PDC.4",
        ),
        serialization_alias="PDC.4",
        title="Device Family Name",
        description="O | Item #01250 | LEN:60",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_5",
            "generic_name",
            "PDC.5",
        ),
        serialization_alias="PDC.5",
        title="Generic Name",
        description="O | Item #01251",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_6: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_6",
            "model_identifier",
            "PDC.6",
        ),
        serialization_alias="PDC.6",
        title="Model Identifier",
        description="O | Item #01252 | LEN:60",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pdc_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_7",
            "catalogue_identifier",
            "PDC.7",
        ),
        serialization_alias="PDC.7",
        title="Catalogue Identifier",
        description="O | Item #01253 | LEN:60",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_8: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_8",
            "other_identifier",
            "PDC.8",
        ),
        serialization_alias="PDC.8",
        title="Other Identifier",
        description="O | Item #01254 | LEN:60",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pdc_9: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_9",
            "product_code",
            "PDC.9",
        ),
        serialization_alias="PDC.9",
        title="Product Code",
        description="O | Item #01255",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_10",
            "marketing_basis",
            "PDC.10",
        ),
        serialization_alias="PDC.10",
        title="Marketing Basis",
        description="O | Item #01256 | Table 0330 - Marketing basis | LEN:4",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_11",
            "marketing_approval_id",
            "PDC.11",
        ),
        serialization_alias="PDC.11",
        title="Marketing Approval ID",
        description="O | Item #01257 | LEN:60",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_12: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_12",
            "labeled_shelf_life",
            "PDC.12",
        ),
        serialization_alias="PDC.12",
        title="Labeled Shelf Life",
        description="O | Item #01258",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_13: Optional[CQ] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_13",
            "expected_shelf_life",
            "PDC.13",
        ),
        serialization_alias="PDC.13",
        title="Expected Shelf Life",
        description="O | Item #01259",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'CQ', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_14: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_14",
            "date_first_marketed",
            "PDC.14",
        ),
        serialization_alias="PDC.14",
        title="Date First Marketed",
        description="O | Item #01260",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pdc_15: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pdc_15",
            "date_last_marketed",
            "PDC.15",
        ),
        serialization_alias="PDC.15",
        title="Date Last Marketed",
        description="O | Item #01261",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
