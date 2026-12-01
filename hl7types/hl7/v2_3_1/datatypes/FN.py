"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: FN
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite


class FN(HL7Composite):
    """Family + last name prefix (S2.8.30).

    Attributes
    ----------
    fn_1 : str | None
        FN.1 (opt) - family name (ST)

    fn_2 : str | None
        FN.2 (opt) - last name prefix (ST)
    """

    datatype_id = 'FN'
    version = '2.3.1'

    fn_1: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fn_1",
            "family_name",
            "FN.1",
        ),
        serialization_alias="FN.1",
        title="family name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    fn_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "fn_2",
            "last_name_prefix",
            "FN.2",
        ),
        serialization_alias="FN.2",
        title="last name prefix",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
