"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: DLD
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .TS import TS


class DLD(HL7Composite):
    """Discharge location and date (S2.A.1.17).

    Attributes
    ----------
    dld_1 : str | None
        DLD.1 (opt) - Discharge Location (IS)

    dld_2 : TS | None
        DLD.2 (opt) - Effective Date (TS)
    """

    datatype_id = 'DLD'
    version = '2.5.1'

    dld_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "dld_1",
            "discharge_location",
            "DLD.1",
        ),
        serialization_alias="DLD.1",
        title="Discharge Location",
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
        title="Effective Date",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
