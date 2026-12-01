"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: OM2
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class OM2(HL7Segment):
    """NUMERIC OBSERVATION (S7.6.5).

    Attributes
    ----------
    om2_1 : str | None
        OM2.1 - Segment Type ID (ST) NA S7.6.9.1

    om2_2 : str | None
        OM2.2 - Sequence Number - Test/ Observation Master File (NM) NA S7.6.9.2

    om2_3 : CE | None
        OM2.3 - Units of Measure (CE) NA S7.6.5.3

    om2_4 : str | None
        OM2.4 - Range of Decimal Precision (NM) NA S7.6.5.4

    om2_5 : CE | None
        OM2.5 - Corresponding SI Units of Measure (CE) NA S7.6.5.5

    om2_6 : list[str]
        OM2.6 - SI Conversion Factor (TX) R rep S7.6.5.6

    om2_7 : list[str] | None
        OM2.7 - Reference (normal) range - ordinal & continuous observations (CM) NA rep S7.6.5.7

    om2_8 : str | None
        OM2.8 - Critical range for ordinal and continuous observations (CM) NA S7.6.5.8

    om2_9 : str | None
        OM2.9 - Absolute range for ordinal and continuous observations (CM) NA S7.6.5.9

    om2_10 : list[str] | None
        OM2.10 - Delta Check Criteria (CM) NA rep S7.6.5.10

    om2_11 : str | None
        OM2.11 - Minimum Meaningful Increments (NM) NA S7.6.5.11
    """

    segment_id = 'OM2'
    version = '2.2'

    om2_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_1",
            "segment_type_id",
            "OM2.1",
        ),
        serialization_alias="OM2.1",
        title="Segment Type ID",
        description="NA | Item #00585 | LEN:3",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_2",
            "sequence_number_test_observation_master_file",
            "OM2.2",
        ),
        serialization_alias="OM2.2",
        title="Sequence Number - Test/ Observation Master File",
        description="NA | Item #00586 | LEN:4",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_3: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_3",
            "units_of_measure",
            "OM2.3",
        ),
        serialization_alias="OM2.3",
        title="Units of Measure",
        description="NA | Item #00627",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_4",
            "range_of_decimal_precision",
            "OM2.4",
        ),
        serialization_alias="OM2.4",
        title="Range of Decimal Precision",
        description="NA | Item #00628 | LEN:10",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_5",
            "corresponding_si_units_of_measure",
            "OM2.5",
        ),
        serialization_alias="OM2.5",
        title="Corresponding SI Units of Measure",
        description="NA | Item #00629",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_6: List[str] = Field(
        min_length=1,
        validation_alias=AliasChoices(
            "om2_6",
            "si_conversion_factor",
            "OM2.6",
        ),
        serialization_alias="OM2.6",
        title="SI Conversion Factor",
        description="R | Item #00630",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'TX', "hl7_min_occurs": 1, "hl7_max_occurs": None},
    )

    om2_7: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_7",
            "reference_normal_range_ordinal_continuous_observations",
            "OM2.7",
        ),
        serialization_alias="OM2.7",
        title="Reference (normal) range - ordinal & continuous observations",
        description="NA | Item #00631",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    om2_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_8",
            "critical_range_for_ordinal_and_continuous_observations",
            "OM2.8",
        ),
        serialization_alias="OM2.8",
        title="Critical range for ordinal and continuous observations",
        description="NA | Item #00632",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_9",
            "absolute_range_for_ordinal_and_continuous_observations",
            "OM2.9",
        ),
        serialization_alias="OM2.9",
        title="Absolute range for ordinal and continuous observations",
        description="NA | Item #00633",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    om2_10: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_10",
            "delta_check_criteria",
            "OM2.10",
        ),
        serialization_alias="OM2.10",
        title="Delta Check Criteria",
        description="NA | Item #00634",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    om2_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "om2_11",
            "minimum_meaningful_increments",
            "OM2.11",
        ),
        serialization_alias="OM2.11",
        title="Minimum Meaningful Increments",
        description="NA | Item #00635 | LEN:20",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("om2_2", "om2_4", "om2_11", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
