"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_SPS
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE


class CM_SPS(HL7Composite):
    """Specimen source.

    Attributes
    ----------
    cm_sps_1 : CE | None
        CM_SPS.1 (opt) - specimen source name or code (CE)

    cm_sps_2 : str | None
        CM_SPS.2 (opt) - additives (TX)

    cm_sps_3 : str | None
        CM_SPS.3 (opt) - freetext (TX)

    cm_sps_4 : CE | None
        CM_SPS.4 (opt) - body site (CE)

    cm_sps_5 : CE | None
        CM_SPS.5 (opt) - site modifier (CE)

    cm_sps_6 : CE | None
        CM_SPS.6 (opt) - collection modifier method code (CE)
    """

    datatype_id = 'CM_SPS'
    version = '2.3'

    cm_sps_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_sps_1",
            "specimen_source_name_or_code",
            "CM_SPS.1",
        ),
        serialization_alias="CM_SPS.1",
        title="specimen source name or code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_sps_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_sps_2",
            "additives",
            "CM_SPS.2",
        ),
        serialization_alias="CM_SPS.2",
        title="additives",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_sps_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_sps_3",
            "freetext",
            "CM_SPS.3",
        ),
        serialization_alias="CM_SPS.3",
        title="freetext",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_sps_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_sps_4",
            "body_site",
            "CM_SPS.4",
        ),
        serialization_alias="CM_SPS.4",
        title="body site",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_sps_5: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_sps_5",
            "site_modifier",
            "CM_SPS.5",
        ),
        serialization_alias="CM_SPS.5",
        title="site modifier",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_sps_6: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_sps_6",
            "collection_modifier_method_code",
            "CM_SPS.6",
        ),
        serialization_alias="CM_SPS.6",
        title="collection modifier method code",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
