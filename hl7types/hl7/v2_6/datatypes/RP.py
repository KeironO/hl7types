"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: RP
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .HD import HD


class RP(HL7Composite):
    """Reference pointer (S2.A.65).

    Attributes
    ----------
    rp_1 : str | None
        RP.1 (opt) - Pointer (ST)

    rp_2 : HD | None
        RP.2 (opt) - Application ID (HD)

    rp_3 : str | None
        RP.3 (opt) - Type of Data (ID)

    rp_4 : str | None
        RP.4 (opt) - Subtype (ID)
    """

    datatype_id = 'RP'
    version = '2.6'

    rp_1: Optional[str] = Field(
        default=None,
        max_length=999,
        validation_alias=AliasChoices(
            "rp_1",
            "pointer",
            "RP.1",
        ),
        serialization_alias="RP.1",
        title="Pointer",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rp_2: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "rp_2",
            "application_id",
            "RP.2",
        ),
        serialization_alias="RP.2",
        title="Application ID",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rp_3: Optional[str] = Field(
        default=None,
        max_length=11,
        validation_alias=AliasChoices(
            "rp_3",
            "type_of_data",
            "RP.3",
        ),
        serialization_alias="RP.3",
        title="Type of Data",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    rp_4: Optional[str] = Field(
        default=None,
        max_length=32,
        validation_alias=AliasChoices(
            "rp_4",
            "subtype",
            "RP.4",
        ),
        serialization_alias="RP.4",
        title="Subtype",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
