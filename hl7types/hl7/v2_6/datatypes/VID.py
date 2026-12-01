"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: VID
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CWE import CWE


class VID(HL7Composite):
    """Version identifier (S2.A.81).

    Attributes
    ----------
    vid_1 : str | None
        VID.1 (opt) - Version ID (ID)

    vid_2 : CWE | None
        VID.2 (opt) - Internationalization Code (CWE)

    vid_3 : CWE | None
        VID.3 (opt) - International Version ID (CWE)
    """

    datatype_id = 'VID'
    version = '2.6'

    vid_1: Optional[str] = Field(
        default=None,
        max_length=5,
        validation_alias=AliasChoices(
            "vid_1",
            "version_id",
            "VID.1",
        ),
        serialization_alias="VID.1",
        title="Version ID",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    vid_2: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "vid_2",
            "internationalization_code",
            "VID.2",
        ),
        serialization_alias="VID.2",
        title="Internationalization Code",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    vid_3: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "vid_3",
            "international_version_id",
            "VID.3",
        ),
        serialization_alias="VID.3",
        title="International Version ID",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
