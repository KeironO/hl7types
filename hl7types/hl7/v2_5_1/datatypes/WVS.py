"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: WVS
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class WVS(HL7Composite):
    """Waveform source (S2.A.1.84).

    Attributes
    ----------
    wvs_1 : str | None
        WVS.1 (opt) - Source One Name (ST)

    wvs_2 : str | None
        WVS.2 (opt) - Source Two Name (ST)
    """

    datatype_id = 'WVS'
    version = '2.5.1'

    wvs_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "wvs_1",
            "source_one_name",
            "WVS.1",
        ),
        serialization_alias="WVS.1",
        title="Source One Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    wvs_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "wvs_2",
            "source_two_name",
            "WVS.2",
        ),
        serialization_alias="WVS.2",
        title="Source Two Name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
