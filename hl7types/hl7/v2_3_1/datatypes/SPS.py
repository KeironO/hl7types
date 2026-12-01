"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SPS
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE


class SPS(HL7Composite):
    """Specimen source.

    Attributes
    ----------
    sps_1 : CE | None
        SPS.1 (opt) - specimen source name or code (CE)

    sps_2 : str | None
        SPS.2 (opt) - additives (TX)

    sps_3 : str | None
        SPS.3 (opt) - freetext (TX)

    sps_4 : CE | None
        SPS.4 (opt) - body site (CE)

    sps_5 : CE | None
        SPS.5 (opt) - site modifier (CE)

    sps_6 : CE | None
        SPS.6 (opt) - collection modifier method code (CE)

    sps_7 : CE | None
        SPS.7 (opt) - specimen role (CE)
    """

    datatype_id = 'SPS'
    version = '2.3.1'

    sps_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_1",
            "specimen_source_name_or_code",
            "SPS.1",
        ),
        serialization_alias="SPS.1",
        title="specimen source name or code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_2",
            "additives",
            "SPS.2",
        ),
        serialization_alias="SPS.2",
        title="additives",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_3",
            "freetext",
            "SPS.3",
        ),
        serialization_alias="SPS.3",
        title="freetext",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_4",
            "body_site",
            "SPS.4",
        ),
        serialization_alias="SPS.4",
        title="body site",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_5",
            "site_modifier",
            "SPS.5",
        ),
        serialization_alias="SPS.5",
        title="site modifier",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_6",
            "collection_modifier_method_code",
            "SPS.6",
        ),
        serialization_alias="SPS.6",
        title="collection modifier method code",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_7: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_7",
            "specimen_role",
            "SPS.7",
        ),
        serialization_alias="SPS.7",
        title="specimen role",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
