"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: DLD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class DLD(HL7Composite):
    """Discharge location.

    Attributes
    ----------
    dld_1 : str | None
        DLD.1 (opt) - discharge location (IS)

    dld_2 : TS | None
        DLD.2 (opt) - effective date (TS)
    """

    datatype_id = 'DLD'
    version = '2.3.1'

    dld_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dld_1",
            "discharge_location",
            "DLD.1",
        ),
        serialization_alias="DLD.1",
        title="discharge location",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    dld_2: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dld_2",
            "effective_date",
            "DLD.2",
        ),
        serialization_alias="DLD.2",
        title="effective date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
