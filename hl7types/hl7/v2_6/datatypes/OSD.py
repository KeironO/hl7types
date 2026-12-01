"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: OSD
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Composite

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class OSD(HL7Composite):
    """Order sequence definition (S2.A.50).

    Attributes
    ----------
    osd_1 : str
        OSD.1 (req) - Sequence/Results Flag (ID)

    osd_2 : str
        OSD.2 (req) - Placer Order Number: Entity Identifier (ST)

    osd_3 : str | None
        OSD.3 (opt) - Placer Order Number: Namespace ID (IS)

    osd_4 : str
        OSD.4 (req) - Filler Order Number: Entity Identifier (ST)

    osd_5 : str | None
        OSD.5 (opt) - Filler Order Number: Namespace ID (IS)

    osd_6 : str | None
        OSD.6 (opt) - Sequence Condition Value (ST)

    osd_7 : str | None
        OSD.7 (opt) - Maximum Number of Repeats (NM)

    osd_8 : str
        OSD.8 (req) - Placer Order Number: Universal ID (ST)

    osd_9 : str | None
        OSD.9 (opt) - Placer Order Number: Universal ID Type (ID)

    osd_10 : str
        OSD.10 (req) - Filler Order Number: Universal ID (ST)

    osd_11 : str | None
        OSD.11 (opt) - Filler Order Number: Universal ID Type (ID)
    """

    datatype_id = 'OSD'
    version = '2.6'

    osd_1: str = Field(
        max_length=1,
        validation_alias=AliasChoices(
            "osd_1",
            "sequence_results_flag",
            "OSD.1",
        ),
        serialization_alias="OSD.1",
        title="Sequence/Results Flag",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    osd_2: str = Field(
        max_length=15,
        validation_alias=AliasChoices(
            "osd_2",
            "placer_order_number_entity_identifier",
            "OSD.2",
        ),
        serialization_alias="OSD.2",
        title="Placer Order Number: Entity Identifier",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    osd_3: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "osd_3",
            "placer_order_number_namespace_id",
            "OSD.3",
        ),
        serialization_alias="OSD.3",
        title="Placer Order Number: Namespace ID",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    osd_4: str = Field(
        max_length=15,
        validation_alias=AliasChoices(
            "osd_4",
            "filler_order_number_entity_identifier",
            "OSD.4",
        ),
        serialization_alias="OSD.4",
        title="Filler Order Number: Entity Identifier",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    osd_5: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "osd_5",
            "filler_order_number_namespace_id",
            "OSD.5",
        ),
        serialization_alias="OSD.5",
        title="Filler Order Number: Namespace ID",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    osd_6: Optional[str] = Field(
        default=None,
        max_length=12,
        validation_alias=AliasChoices(
            "osd_6",
            "sequence_condition_value",
            "OSD.6",
        ),
        serialization_alias="OSD.6",
        title="Sequence Condition Value",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    osd_7: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "osd_7",
            "maximum_number_of_repeats",
            "OSD.7",
        ),
        serialization_alias="OSD.7",
        title="Maximum Number of Repeats",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    osd_8: str = Field(
        max_length=15,
        validation_alias=AliasChoices(
            "osd_8",
            "placer_order_number_universal_id",
            "OSD.8",
        ),
        serialization_alias="OSD.8",
        title="Placer Order Number: Universal ID",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    osd_9: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "osd_9",
            "placer_order_number_universal_id_type",
            "OSD.9",
        ),
        serialization_alias="OSD.9",
        title="Placer Order Number: Universal ID Type",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    osd_10: str = Field(
        max_length=15,
        validation_alias=AliasChoices(
            "osd_10",
            "filler_order_number_universal_id",
            "OSD.10",
        ),
        serialization_alias="OSD.10",
        title="Filler Order Number: Universal ID",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    osd_11: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "osd_11",
            "filler_order_number_universal_id_type",
            "OSD.11",
        ),
        serialization_alias="OSD.11",
        title="Filler Order Number: Universal ID Type",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("osd_7", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
