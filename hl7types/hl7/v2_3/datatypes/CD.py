"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class CD(HL7Composite):
    """Channel definition (S2.8.2).

    Attributes
    ----------
    cd_1 : str | None
        CD.1 (opt) - channel identifier (CM)

    cd_2 : str | None
        CD.2 (opt) - electrode names (CM)

    cd_3 : str | None
        CD.3 (opt) - channel sensitivity/units (CM)

    cd_4 : str | None
        CD.4 (opt) - calibration parameters (CM)

    cd_5 : str | None
        CD.5 (opt) - sampling frequency (NM)

    cd_6 : str | None
        CD.6 (opt) - minimum/maximum data values (CM)
    """

    datatype_id = 'CD'
    version = '2.3'

    cd_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_1",
            "channel_identifier",
            "CD.1",
        ),
        serialization_alias="CD.1",
        title="channel identifier",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_2",
            "electrode_names",
            "CD.2",
        ),
        serialization_alias="CD.2",
        title="electrode names",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_3",
            "channel_sensitivity_units",
            "CD.3",
        ),
        serialization_alias="CD.3",
        title="channel sensitivity/units",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_4",
            "calibration_parameters",
            "CD.4",
        ),
        serialization_alias="CD.4",
        title="calibration parameters",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_5",
            "sampling_frequency",
            "CD.5",
        ),
        serialization_alias="CD.5",
        title="sampling frequency",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cd_6: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cd_6",
            "minimum_maximum_data_values",
            "CD.6",
        ),
        serialization_alias="CD.6",
        title="minimum/maximum data values",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cd_5", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
