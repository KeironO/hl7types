"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RXC
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class RXC(HL7Segment):
    """Pharmacy/Treatment Component Order (S4.A.3).

    Attributes
    ----------
    rxc_1 : str
        RXC.1 - RX Component Type (ID) R S4.A.3.1 | 0166 - RX Component Type

    rxc_2 : CWE
        RXC.2 - Component Code (CWE) R S4.A.3.2 | 9999 - no table for CE

    rxc_3 : str
        RXC.3 - Component Amount (NM) R S4.A.3.3

    rxc_4 : CWE
        RXC.4 - Component Units (CWE) R S4.A.3.4 | 9999 - no table for CE

    rxc_5 : str | None
        RXC.5 - Component Strength (NM) O S4.A.3.5

    rxc_6 : CWE | None
        RXC.6 - Component Strength Units (CWE) O S4.A.3.6 | 9999 - no table for CE

    rxc_7 : list[CWE] | None
        RXC.7 - Supplementary Code (CWE) O rep S4.A.1.24 | 9999 - no table for CE

    rxc_8 : str | None
        RXC.8 - Component Drug Strength Volume (NM) O S4.A.3.8

    rxc_9 : CWE | None
        RXC.9 - Component Drug Strength Volume Units (CWE) O S4.A.3.9 | 9999 - no table for CE

    rxc_10 : str | None
        RXC.10 - Dispense Amount (NM) C S4.A.3.10

    rxc_11 : CWE | None
        RXC.11 - Dispense Units (CWE) C S4.A.3.11 | 9999 - no table for CE
    """

    segment_id = 'RXC'
    version = '2.8.1'

    rxc_1: str = Field(
        validation_alias=AliasChoices(
            "rxc_1",
            "rx_component_type",
            "RXC.1",
        ),
        serialization_alias="RXC.1",
        title="RX Component Type",
        description="R | Item #00313 | Table 0166 - RX Component Type | LEN:1",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxc_2: CWE = Field(
        validation_alias=AliasChoices(
            "rxc_2",
            "component_code",
            "RXC.2",
        ),
        serialization_alias="RXC.2",
        title="Component Code",
        description="R | Item #00314 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxc_3: str = Field(
        validation_alias=AliasChoices(
            "rxc_3",
            "component_amount",
            "RXC.3",
        ),
        serialization_alias="RXC.3",
        title="Component Amount",
        description="R | Item #00315",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxc_4: CWE = Field(
        validation_alias=AliasChoices(
            "rxc_4",
            "component_units",
            "RXC.4",
        ),
        serialization_alias="RXC.4",
        title="Component Units",
        description="R | Item #00316 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    rxc_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxc_5",
            "component_strength",
            "RXC.5",
        ),
        serialization_alias="RXC.5",
        title="Component Strength",
        description="O | Item #01124",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxc_6: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxc_6",
            "component_strength_units",
            "RXC.6",
        ),
        serialization_alias="RXC.6",
        title="Component Strength Units",
        description="O | Item #01125 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxc_7: Optional[List[CWE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxc_7",
            "supplementary_code",
            "RXC.7",
        ),
        serialization_alias="RXC.7",
        title="Supplementary Code",
        description="O | Item #01476 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    rxc_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxc_8",
            "component_drug_strength_volume",
            "RXC.8",
        ),
        serialization_alias="RXC.8",
        title="Component Drug Strength Volume",
        description="O | Item #01671",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxc_9: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxc_9",
            "component_drug_strength_volume_units",
            "RXC.9",
        ),
        serialization_alias="RXC.9",
        title="Component Drug Strength Volume Units",
        description="O | Item #01672 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxc_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxc_10",
            "dispense_amount",
            "RXC.10",
        ),
        serialization_alias="RXC.10",
        title="Dispense Amount",
        description="C | Item #03314",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rxc_11: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rxc_11",
            "dispense_units",
            "RXC.11",
        ),
        serialization_alias="RXC.11",
        title="Dispense Units",
        description="C | Item #03315 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("rxc_3", "rxc_5", "rxc_8", "rxc_10", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
