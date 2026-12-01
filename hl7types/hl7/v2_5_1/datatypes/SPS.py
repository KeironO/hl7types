"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: SPS
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CWE import CWE


class SPS(HL7Composite):
    """Specimen source (S2.A.1.72).

    Attributes
    ----------
    sps_1 : CWE | None
        SPS.1 (opt) - Specimen Source Name or Code (CWE)

    sps_2 : CWE | None
        SPS.2 (opt) - Additives (CWE)

    sps_3 : str | None
        SPS.3 (opt) - Specimen Collection Method (TX)

    sps_4 : CWE | None
        SPS.4 (opt) - Body Site (CWE)

    sps_5 : CWE | None
        SPS.5 (opt) - Site Modifier (CWE)

    sps_6 : CWE | None
        SPS.6 (opt) - Collection Method Modifier Code (CWE)

    sps_7 : CWE | None
        SPS.7 (opt) - Specimen Role (CWE)
    """

    datatype_id = 'SPS'
    version = '2.5.1'

    sps_1: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_1",
            "specimen_source_name_or_code",
            "SPS.1",
        ),
        serialization_alias="SPS.1",
        title="Specimen Source Name or Code",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_2",
            "additives",
            "SPS.2",
        ),
        serialization_alias="SPS.2",
        title="Additives",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_3",
            "specimen_collection_method",
            "SPS.3",
        ),
        serialization_alias="SPS.3",
        title="Specimen Collection Method",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_4: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_4",
            "body_site",
            "SPS.4",
        ),
        serialization_alias="SPS.4",
        title="Body Site",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_5: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_5",
            "site_modifier",
            "SPS.5",
        ),
        serialization_alias="SPS.5",
        title="Site Modifier",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_6: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_6",
            "collection_method_modifier_code",
            "SPS.6",
        ),
        serialization_alias="SPS.6",
        title="Collection Method Modifier Code",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    sps_7: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "sps_7",
            "specimen_role",
            "SPS.7",
        ),
        serialization_alias="SPS.7",
        title="Specimen Role",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
