"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CNE
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Composite

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class CNE(HL7Composite):
    """Coded with no exceptions (S2.A.8).

    Attributes
    ----------
    cne_1 : str
        CNE.1 (req) - Identifier (ST)

    cne_2 : str | None
        CNE.2 (opt) - Text (ST)

    cne_3 : str | None
        CNE.3 (opt) - Name of Coding System (ID)

    cne_4 : str | None
        CNE.4 (opt) - Alternate Identifier (ST)

    cne_5 : str | None
        CNE.5 (opt) - Alternate Text (ST)

    cne_6 : str | None
        CNE.6 (opt) - Name of Alternate Coding System (ID)

    cne_7 : str | None
        CNE.7 (opt) - Coding System Version ID (ST)

    cne_8 : str | None
        CNE.8 (opt) - Alternate Coding System Version ID (ST)

    cne_9 : str | None
        CNE.9 (opt) - Original Text (ST)

    cne_10 : str | None
        CNE.10 (opt) - Second Alternate Identifier (ST)

    cne_11 : str | None
        CNE.11 (opt) - Second Alternate Text (ST)

    cne_12 : str | None
        CNE.12 (opt) - Name of Second Alternate Coding System (ID)

    cne_13 : str | None
        CNE.13 (opt) - Second Alternate Coding System Version ID (ST)

    cne_14 : str | None
        CNE.14 (opt) - Coding System OID (ST)

    cne_15 : str | None
        CNE.15 (opt) - Value Set OID (ST)

    cne_16 : str | None
        CNE.16 (opt) - Value Set Version ID (DTM)

    cne_17 : str | None
        CNE.17 (opt) - Alternate Coding System OID (ST)

    cne_18 : str | None
        CNE.18 (opt) - Alternate Value Set OID (ST)

    cne_19 : str | None
        CNE.19 (opt) - Alternate Value Set Version ID (DTM)

    cne_20 : str | None
        CNE.20 (opt) - Second Alternate Coding System OID (ST)

    cne_21 : str | None
        CNE.21 (opt) - Second Alternate Value Set OID (ST)

    cne_22 : str | None
        CNE.22 (opt) - Second Alternate Value Set Version ID (DTM)
    """

    datatype_id = 'CNE'
    version = '2.7.1'

    cne_1: str = Field(
        validation_alias=AliasChoices(
            "cne_1",
            "identifier",
            "CNE.1",
        ),
        serialization_alias="CNE.1",
        title="Identifier",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    cne_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_2",
            "text",
            "CNE.2",
        ),
        serialization_alias="CNE.2",
        title="Text",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_3: Optional[str] = Field(
        default=None,
        max_length=12,
        validation_alias=AliasChoices(
            "cne_3",
            "name_of_coding_system",
            "CNE.3",
        ),
        serialization_alias="CNE.3",
        title="Name of Coding System",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_4",
            "alternate_identifier",
            "CNE.4",
        ),
        serialization_alias="CNE.4",
        title="Alternate Identifier",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_5: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_5",
            "alternate_text",
            "CNE.5",
        ),
        serialization_alias="CNE.5",
        title="Alternate Text",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_6: Optional[str] = Field(
        default=None,
        max_length=12,
        validation_alias=AliasChoices(
            "cne_6",
            "name_of_alternate_coding_system",
            "CNE.6",
        ),
        serialization_alias="CNE.6",
        title="Name of Alternate Coding System",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_7: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_7",
            "coding_system_version_id",
            "CNE.7",
        ),
        serialization_alias="CNE.7",
        title="Coding System Version ID",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_8",
            "alternate_coding_system_version_id",
            "CNE.8",
        ),
        serialization_alias="CNE.8",
        title="Alternate Coding System Version ID",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_9",
            "original_text",
            "CNE.9",
        ),
        serialization_alias="CNE.9",
        title="Original Text",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_10",
            "second_alternate_identifier",
            "CNE.10",
        ),
        serialization_alias="CNE.10",
        title="Second Alternate Identifier",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_11",
            "second_alternate_text",
            "CNE.11",
        ),
        serialization_alias="CNE.11",
        title="Second Alternate Text",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_12: Optional[str] = Field(
        default=None,
        max_length=12,
        validation_alias=AliasChoices(
            "cne_12",
            "name_of_second_alternate_coding_system",
            "CNE.12",
        ),
        serialization_alias="CNE.12",
        title="Name of Second Alternate Coding System",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_13",
            "second_alternate_coding_system_version_id",
            "CNE.13",
        ),
        serialization_alias="CNE.13",
        title="Second Alternate Coding System Version ID",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_14: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_14",
            "coding_system_oid",
            "CNE.14",
        ),
        serialization_alias="CNE.14",
        title="Coding System OID",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_15: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_15",
            "value_set_oid",
            "CNE.15",
        ),
        serialization_alias="CNE.15",
        title="Value Set OID",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_16: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_16",
            "value_set_version_id",
            "CNE.16",
        ),
        serialization_alias="CNE.16",
        title="Value Set Version ID",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_17: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_17",
            "alternate_coding_system_oid",
            "CNE.17",
        ),
        serialization_alias="CNE.17",
        title="Alternate Coding System OID",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_18: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_18",
            "alternate_value_set_oid",
            "CNE.18",
        ),
        serialization_alias="CNE.18",
        title="Alternate Value Set OID",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_19: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_19",
            "alternate_value_set_version_id",
            "CNE.19",
        ),
        serialization_alias="CNE.19",
        title="Alternate Value Set Version ID",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_20: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_20",
            "second_alternate_coding_system_oid",
            "CNE.20",
        ),
        serialization_alias="CNE.20",
        title="Second Alternate Coding System OID",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_21: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_21",
            "second_alternate_value_set_oid",
            "CNE.21",
        ),
        serialization_alias="CNE.21",
        title="Second Alternate Value Set OID",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cne_22: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cne_22",
            "second_alternate_value_set_version_id",
            "CNE.22",
        ),
        serialization_alias="CNE.22",
        title="Second Alternate Value Set Version ID",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("cne_16", "cne_19", "cne_22", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
