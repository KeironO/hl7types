"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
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
    """Channel definition (S2.9.2).

    Attributes
    ----------
    cd_1 : WVI | None
        CD.1 (opt) - channel identifier (WVI)

    cd_2 : WVS | None
        CD.2 (opt) - waveform source (WVS)

    cd_3 : CSU | None
        CD.3 (opt) - channel sensitivity/units (CSU)

    cd_4 : CCP | None
        CD.4 (opt) - channel calibration parameters (CCP)

    cd_5 : str | None
        CD.5 (opt) - channel sampling frequency (NM)

    cd_6 : NR | None
        CD.6 (opt) - minimum/maximum data values (NR)
    """

    datatype_id = 'CD'
    version = '2.4'

    cd_1: Optional[WVI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_1",
            "channel_identifier",
            "CD.1",
        ),
        serialization_alias="CD.1",
        title="channel identifier",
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
        title="waveform source",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'WVS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_3: Optional[CSU] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_3",
            "channel_sensitivity_units",
            "CD.3",
        ),
        serialization_alias="CD.3",
        title="channel sensitivity/units",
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
        title="channel calibration parameters",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CCP', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_5",
            "channel_sampling_frequency",
            "CD.5",
        ),
        serialization_alias="CD.5",
        title="channel sampling frequency",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_6: Optional[NR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_6",
            "minimum_maximum_data_values",
            "CD.6",
        ),
        serialization_alias="CD.6",
        title="minimum/maximum data values",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'NR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cd_5", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
