"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: OM2
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.DLT import DLT
from ..datatypes.NR import NR
from ..datatypes.RFR import RFR

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class OM2(HL7Segment):
    """Numeric Observation (S8.8.4).

    Attributes
    ----------
    om2_1 : str | None
        OM2.1 - Sequence Number - Test/ Observation Master File (NM) O S8.8.9.1

    om2_2 : CE | None
        OM2.2 - Units of Measure (CE) O S8.8.4.2 | 9999 - for unknown CE data elements

    om2_3 : list[str] | None
        OM2.3 - Range of Decimal Precision (NM) O rep S8.8.4.3

    om2_4 : CE | None
        OM2.4 - Corresponding SI Units of Measure (CE) O S8.8.4.4 | 9999 - for unknown CE data elements

    om2_5 : str | None
        OM2.5 - SI Conversion Factor (TX) O S8.8.4.5

    om2_6 : RFR | None
        OM2.6 - Reference (Normal) Range - Ordinal and Continuous Observations (RFR) O S8.8.4.6

    om2_7 : NR | None
        OM2.7 - Critical Range for Ordinal and Continuous Observations (NR) O S8.8.4.7

    om2_8 : RFR | None
        OM2.8 - Absolute Range for Ordinal and Continuous Observations (RFR) O S8.8.4.8

    om2_9 : list[DLT] | None
        OM2.9 - Delta Check Criteria (DLT) O rep S8.8.4.9

    om2_10 : str | None
        OM2.10 - Minimum Meaningful Increments (NM) O S8.8.4.10
    """

    segment_id = 'OM2'
    version = '2.4'

    om2_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_1",
            "sequence_number_test_observation_master_file",
            "OM2.1",
        ),
        serialization_alias="OM2.1",
        title="Sequence Number - Test/ Observation Master File",
        description="O | Item #00586 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_2",
            "units_of_measure",
            "OM2.2",
        ),
        serialization_alias="OM2.2",
        title="Units of Measure",
        description=(
            "O | Item #00627 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_3: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_3",
            "range_of_decimal_precision",
            "OM2.3",
        ),
        serialization_alias="OM2.3",
        title="Range of Decimal Precision",
        description="O | Item #00628 | LEN:10",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    om2_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_4",
            "corresponding_si_units_of_measure",
            "OM2.4",
        ),
        serialization_alias="OM2.4",
        title="Corresponding SI Units of Measure",
        description=(
            "O | Item #00629 | Table 9999 - for unknown CE data elements"
        ),
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_5",
            "si_conversion_factor",
            "OM2.5",
        ),
        serialization_alias="OM2.5",
        title="SI Conversion Factor",
        description="O | Item #00630",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_6: Optional[RFR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_6",
            "reference_normal_range_ordinal_and_continuous_observations",
            "OM2.6",
        ),
        serialization_alias="OM2.6",
        title="Reference (Normal) Range - Ordinal and Continuous Observations",
        description="O | Item #00631",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'RFR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_7: Optional[NR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_7",
            "critical_range_for_ordinal_and_continuous_observations",
            "OM2.7",
        ),
        serialization_alias="OM2.7",
        title="Critical Range for Ordinal and Continuous Observations",
        description="O | Item #00632",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'NR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_8: Optional[RFR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_8",
            "absolute_range_for_ordinal_and_continuous_observations",
            "OM2.8",
        ),
        serialization_alias="OM2.8",
        title="Absolute Range for Ordinal and Continuous Observations",
        description="O | Item #00633",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'RFR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_9: Optional[List[DLT]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_9",
            "delta_check_criteria",
            "OM2.9",
        ),
        serialization_alias="OM2.9",
        title="Delta Check Criteria",
        description="O | Item #00634",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'DLT', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    om2_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_10",
            "minimum_meaningful_increments",
            "OM2.10",
        ),
        serialization_alias="OM2.10",
        title="Minimum Meaningful Increments",
        description="O | Item #00635 | LEN:20",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("om2_1", "om2_3", "om2_10", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
