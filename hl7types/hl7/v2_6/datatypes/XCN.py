"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: XCN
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
from .HD import HD

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')


class XCN(HL7Composite):
    """Extended composite id number and name for persons (S2.A.86).

    Attributes
    ----------
    xcn_1 : str | None
        XCN.1 (opt) - ID Number (ST)

    xcn_2 : FN | None
        XCN.2 (opt) - Family Name (FN)

    xcn_3 : str | None
        XCN.3 (opt) - Given Name (ST)

    xcn_4 : str | None
        XCN.4 (opt) - Second and Further Given Names or Initials Thereof (ST)

    xcn_5 : str | None
        XCN.5 (opt) - Suffix (e.g., JR or III) (ST)

    xcn_6 : str | None
        XCN.6 (opt) - Prefix (e.g., DR) (ST)

    xcn_7 : str | None
        XCN.7 (opt) - Degree (e.g., MD) (IS)

    xcn_8 : str | None
        XCN.8 (opt) - Source Table (IS)

    xcn_9 : HD | None
        XCN.9 (opt) - Assigning Authority (HD)

    xcn_10 : str | None
        XCN.10 (opt) - Name Type Code (ID)

    xcn_11 : str | None
        XCN.11 (opt) - Identifier Check Digit (ST)

    xcn_12 : str | None
        XCN.12 (opt) - Check Digit Scheme (ID)

    xcn_13 : str | None
        XCN.13 (opt) - Identifier Type Code (ID)

    xcn_14 : HD | None
        XCN.14 (opt) - Assigning Facility (HD)

    xcn_15 : str | None
        XCN.15 (opt) - Name Representation Code (ID)

    xcn_16 : CWE | None
        XCN.16 (opt) - Name Context (CWE)

    xcn_17 : DR | None
        XCN.17 (opt) - Name Validity Range (DR)

    xcn_18 : str | None
        XCN.18 (opt) - Name Assembly Order (ID)

    xcn_19 : str | None
        XCN.19 (opt) - Effective Date (DTM)

    xcn_20 : str | None
        XCN.20 (opt) - Expiration Date (DTM)

    xcn_21 : str | None
        XCN.21 (opt) - Professional Suffix (ST)

    xcn_22 : CWE | None
        XCN.22 (opt) - Assigning Jurisdiction (CWE)

    xcn_23 : CWE | None
        XCN.23 (opt) - Assigning Agency or Department (CWE)
    """

    datatype_id = 'XCN'
    version = '2.6'

    xcn_1: Optional[str] = Field(
        default=None,
        max_length=15,
        validation_alias=AliasChoices(
            "xcn_1",
            "id_number",
            "XCN.1",
        ),
        serialization_alias="XCN.1",
        title="ID Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_2: Optional[FN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xcn_2",
            "family_name",
            "XCN.2",
        ),
        serialization_alias="XCN.2",
        title="Family Name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'FN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_3: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "xcn_3",
            "given_name",
            "XCN.3",
        ),
        serialization_alias="XCN.3",
        title="Given Name",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_4: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "xcn_4",
            "second_and_further_given_names_or_initials_thereof",
            "XCN.4",
        ),
        serialization_alias="XCN.4",
        title="Second and Further Given Names or Initials Thereof",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_5: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "xcn_5",
            "suffix_e_g_jr_or_iii",
            "XCN.5",
        ),
        serialization_alias="XCN.5",
        title="Suffix (e.g., JR or III)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_6: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "xcn_6",
            "prefix_e_g_dr",
            "XCN.6",
        ),
        serialization_alias="XCN.6",
        title="Prefix (e.g., DR)",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_7: Optional[str] = Field(
        default=None,
        max_length=5,
        validation_alias=AliasChoices(
            "xcn_7",
            "degree_e_g_md",
            "XCN.7",
        ),
        serialization_alias="XCN.7",
        title="Degree (e.g., MD)",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_8: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "xcn_8",
            "source_table",
            "XCN.8",
        ),
        serialization_alias="XCN.8",
        title="Source Table",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_9: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xcn_9",
            "assigning_authority",
            "XCN.9",
        ),
        serialization_alias="XCN.9",
        title="Assigning Authority",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_10: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "xcn_10",
            "name_type_code",
            "XCN.10",
        ),
        serialization_alias="XCN.10",
        title="Name Type Code",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_11: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "xcn_11",
            "identifier_check_digit",
            "XCN.11",
        ),
        serialization_alias="XCN.11",
        title="Identifier Check Digit",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_12: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "xcn_12",
            "check_digit_scheme",
            "XCN.12",
        ),
        serialization_alias="XCN.12",
        title="Check Digit Scheme",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_13: Optional[str] = Field(
        default=None,
        max_length=5,
        validation_alias=AliasChoices(
            "xcn_13",
            "identifier_type_code",
            "XCN.13",
        ),
        serialization_alias="XCN.13",
        title="Identifier Type Code",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_14: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xcn_14",
            "assigning_facility",
            "XCN.14",
        ),
        serialization_alias="XCN.14",
        title="Assigning Facility",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_15: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "xcn_15",
            "name_representation_code",
            "XCN.15",
        ),
        serialization_alias="XCN.15",
        title="Name Representation Code",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_16: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xcn_16",
            "name_context",
            "XCN.16",
        ),
        serialization_alias="XCN.16",
        title="Name Context",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_17: Optional[DR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xcn_17",
            "name_validity_range",
            "XCN.17",
        ),
        serialization_alias="XCN.17",
        title="Name Validity Range",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'DR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_18: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "xcn_18",
            "name_assembly_order",
            "XCN.18",
        ),
        serialization_alias="XCN.18",
        title="Name Assembly Order",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_19: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "xcn_19",
            "effective_date",
            "XCN.19",
        ),
        serialization_alias="XCN.19",
        title="Effective Date",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_20: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "xcn_20",
            "expiration_date",
            "XCN.20",
        ),
        serialization_alias="XCN.20",
        title="Expiration Date",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_21: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "xcn_21",
            "professional_suffix",
            "XCN.21",
        ),
        serialization_alias="XCN.21",
        title="Professional Suffix",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_22: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xcn_22",
            "assigning_jurisdiction",
            "XCN.22",
        ),
        serialization_alias="XCN.22",
        title="Assigning Jurisdiction",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    xcn_23: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "xcn_23",
            "assigning_agency_or_department",
            "XCN.23",
        ),
        serialization_alias="XCN.23",
        title="Assigning Agency or Department",
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("xcn_19", "xcn_20", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
