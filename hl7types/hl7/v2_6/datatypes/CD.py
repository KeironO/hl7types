"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: CD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

from .CCP import CCP
from .CSU import CSU
from .NR import NR
from .WVI import WVI
from .WVS import WVS

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CD(HL7Composite):
    """Channel definition (S2.A.5).

    Attributes
    ----------
    cd_1 : WVI | None
        CD.1 (opt) - Channel Identifier (WVI)

    cd_2 : WVS | None
        CD.2 (opt) - Waveform Source (WVS)

    cd_3 : CSU | None
        CD.3 (opt) - Channel Sensitivity and Units (CSU)

    cd_4 : CCP | None
        CD.4 (opt) - Channel Calibration Parameters (CCP)

    cd_5 : str | None
        CD.5 (opt) - Channel Sampling Frequency (NM)

    cd_6 : NR | None
        CD.6 (opt) - Minimum and Maximum Data Values (NR)
    """

    datatype_id = 'CD'
    version = '2.6'

    cd_1: Optional[WVI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_1",
            "channel_identifier",
            "CD.1",
        ),
        serialization_alias="CD.1",
        title="Channel Identifier",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'WVI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_2: Optional[WVS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_2",
            "waveform_source",
            "CD.2",
        ),
        serialization_alias="CD.2",
        title="Waveform Source",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'WVS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_3: Optional[CSU] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_3",
            "channel_sensitivity_and_units",
            "CD.3",
        ),
        serialization_alias="CD.3",
        title="Channel Sensitivity and Units",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CSU', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_4: Optional[CCP] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_4",
            "channel_calibration_parameters",
            "CD.4",
        ),
        serialization_alias="CD.4",
        title="Channel Calibration Parameters",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CCP', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_5: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "cd_5",
            "channel_sampling_frequency",
            "CD.5",
        ),
        serialization_alias="CD.5",
        title="Channel Sampling Frequency",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_6: Optional[NR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_6",
            "minimum_and_maximum_data_values",
            "CD.6",
        ),
        serialization_alias="CD.6",
        title="Minimum and Maximum Data Values",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cd_5", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
