"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: XPN
Type: Datatype
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Composite

from .CWE import CWE
from .DR import DR
from .FN import FN

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class XPN(HL7Composite):
    """Extended person name (S2.A.88).

    Attributes
    ----------
    xpn_1 : FN | None
        XPN.1 (opt) - Family Name (FN)

    xpn_2 : str | None
        XPN.2 (opt) - Given Name (ST)

    xpn_3 : str | None
        XPN.3 (opt) - Second and Further Given Names or Initials Thereof (ST)

    xpn_4 : str | None
        XPN.4 (opt) - Suffix (e.g., JR or III) (ST)

    xpn_5 : str | None
        XPN.5 (opt) - Prefix (e.g., DR) (ST)

    xpn_6 : str | None
        XPN.6 (opt) - Degree (e.g., MD) (IS)

    xpn_7 : str | None
        XPN.7 (opt) - Name Type Code (ID)

    xpn_8 : str | None
        XPN.8 (opt) - Name Representation Code (ID)

    xpn_9 : CWE | None
        XPN.9 (opt) - Name Context (CWE)

    xpn_10 : DR | None
        XPN.10 (opt) - Name Validity Range (DR)

    xpn_11 : str | None
        XPN.11 (opt) - Name Assembly Order (ID)

    xpn_12 : str | None
        XPN.12 (opt) - Effective Date (DTM)

    xpn_13 : str | None
        XPN.13 (opt) - Expiration Date (DTM)

    xpn_14 : str | None
        XPN.14 (opt) - Professional Suffix (ST)
    """

    datatype_id = 'XPN'
    version = '2.6'

    xpn_1: Optional[FN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_1",
            "family_name",
            "XPN.1",
        ),
        serialization_alias="XPN.1",
        title="Family Name",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'FN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_2: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "xpn_2",
            "given_name",
            "XPN.2",
        ),
        serialization_alias="XPN.2",
        title="Given Name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_3: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "xpn_3",
            "second_and_further_given_names_or_initials_thereof",
            "XPN.3",
        ),
        serialization_alias="XPN.3",
        title="Second and Further Given Names or Initials Thereof",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_4: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "xpn_4",
            "suffix_e_g_jr_or_iii",
            "XPN.4",
        ),
        serialization_alias="XPN.4",
        title="Suffix (e.g., JR or III)",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_5: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "xpn_5",
            "prefix_e_g_dr",
            "XPN.5",
        ),
        serialization_alias="XPN.5",
        title="Prefix (e.g., DR)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_6: Optional[str] = Field(
        default=None,
        max_length=6,
        validation_alias=AliasChoices(
            "xpn_6",
            "degree_e_g_md",
            "XPN.6",
        ),
        serialization_alias="XPN.6",
        title="Degree (e.g., MD)",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_7: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "xpn_7",
            "name_type_code",
            "XPN.7",
        ),
        serialization_alias="XPN.7",
        title="Name Type Code",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_8: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "xpn_8",
            "name_representation_code",
            "XPN.8",
        ),
        serialization_alias="XPN.8",
        title="Name Representation Code",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_9: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_9",
            "name_context",
            "XPN.9",
        ),
        serialization_alias="XPN.9",
        title="Name Context",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_10: Optional[DR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xpn_10",
            "name_validity_range",
            "XPN.10",
        ),
        serialization_alias="XPN.10",
        title="Name Validity Range",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'DR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_11: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "xpn_11",
            "name_assembly_order",
            "XPN.11",
        ),
        serialization_alias="XPN.11",
        title="Name Assembly Order",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_12: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "xpn_12",
            "effective_date",
            "XPN.12",
        ),
        serialization_alias="XPN.12",
        title="Effective Date",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_13: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "xpn_13",
            "expiration_date",
            "XPN.13",
        ),
        serialization_alias="XPN.13",
        title="Expiration Date",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xpn_14: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "xpn_14",
            "professional_suffix",
            "XPN.14",
        ),
        serialization_alias="XPN.14",
        title="Professional Suffix",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("xpn_12", "xpn_13", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
