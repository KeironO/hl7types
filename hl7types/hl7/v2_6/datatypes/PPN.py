"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: PPN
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


class PPN(HL7Composite):
    """Performing person time stamp (S2.A.55).

    Attributes
    ----------
    ppn_1 : str | None
        PPN.1 (opt) - ID Number (ST)

    ppn_2 : FN | None
        PPN.2 (opt) - Family Name (FN)

    ppn_3 : str | None
        PPN.3 (opt) - Given Name (ST)

    ppn_4 : str | None
        PPN.4 (opt) - Second and Further Given Names or Initials Thereof (ST)

    ppn_5 : str | None
        PPN.5 (opt) - Suffix (e.g., JR or III) (ST)

    ppn_6 : str | None
        PPN.6 (opt) - Prefix (e.g., DR) (ST)

    ppn_7 : str | None
        PPN.7 (opt) - Degree (e.g., MD) (IS)

    ppn_8 : str | None
        PPN.8 (opt) - Source Table (IS)

    ppn_9 : HD | None
        PPN.9 (opt) - Assigning Authority (HD)

    ppn_10 : str | None
        PPN.10 (opt) - Name Type Code (ID)

    ppn_11 : str | None
        PPN.11 (opt) - Identifier Check Digit (ST)

    ppn_12 : str | None
        PPN.12 (opt) - Check Digit Scheme (ID)

    ppn_13 : str | None
        PPN.13 (opt) - Identifier Type Code (ID)

    ppn_14 : HD | None
        PPN.14 (opt) - Assigning Facility (HD)

    ppn_15 : str | None
        PPN.15 (opt) - Date/Time Action Performed (DTM)

    ppn_16 : str | None
        PPN.16 (opt) - Name Representation Code (ID)

    ppn_17 : CWE | None
        PPN.17 (opt) - Name Context (CWE)

    ppn_18 : DR | None
        PPN.18 (opt) - Name Validity Range (DR)

    ppn_19 : str | None
        PPN.19 (opt) - Name Assembly Order (ID)

    ppn_20 : str | None
        PPN.20 (opt) - Effective Date (DTM)

    ppn_21 : str | None
        PPN.21 (opt) - Expiration Date (DTM)

    ppn_22 : str | None
        PPN.22 (opt) - Professional Suffix (ST)

    ppn_23 : CWE | None
        PPN.23 (opt) - Assigning Jurisdiction (CWE)

    ppn_24 : CWE | None
        PPN.24 (opt) - Assigning Agency or Department (CWE)
    """

    datatype_id = 'PPN'
    version = '2.6'

    ppn_1: Optional[str] = Field(
        default=None,
        max_length=15,
        validation_alias=AliasChoices(
            "ppn_1",
            "id_number",
            "PPN.1",
        ),
        serialization_alias="PPN.1",
        title="ID Number",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_2: Optional[FN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ppn_2",
            "family_name",
            "PPN.2",
        ),
        serialization_alias="PPN.2",
        title="Family Name",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'FN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_3: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "ppn_3",
            "given_name",
            "PPN.3",
        ),
        serialization_alias="PPN.3",
        title="Given Name",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_4: Optional[str] = Field(
        default=None,
        max_length=30,
        validation_alias=AliasChoices(
            "ppn_4",
            "second_and_further_given_names_or_initials_thereof",
            "PPN.4",
        ),
        serialization_alias="PPN.4",
        title="Second and Further Given Names or Initials Thereof",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_5: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "ppn_5",
            "suffix_e_g_jr_or_iii",
            "PPN.5",
        ),
        serialization_alias="PPN.5",
        title="Suffix (e.g., JR or III)",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_6: Optional[str] = Field(
        default=None,
        max_length=20,
        validation_alias=AliasChoices(
            "ppn_6",
            "prefix_e_g_dr",
            "PPN.6",
        ),
        serialization_alias="PPN.6",
        title="Prefix (e.g., DR)",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_7: Optional[str] = Field(
        default=None,
        max_length=5,
        validation_alias=AliasChoices(
            "ppn_7",
            "degree_e_g_md",
            "PPN.7",
        ),
        serialization_alias="PPN.7",
        title="Degree (e.g., MD)",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_8: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "ppn_8",
            "source_table",
            "PPN.8",
        ),
        serialization_alias="PPN.8",
        title="Source Table",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'IS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_9: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ppn_9",
            "assigning_authority",
            "PPN.9",
        ),
        serialization_alias="PPN.9",
        title="Assigning Authority",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_10: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "ppn_10",
            "name_type_code",
            "PPN.10",
        ),
        serialization_alias="PPN.10",
        title="Name Type Code",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_11: Optional[str] = Field(
        default=None,
        max_length=4,
        validation_alias=AliasChoices(
            "ppn_11",
            "identifier_check_digit",
            "PPN.11",
        ),
        serialization_alias="PPN.11",
        title="Identifier Check Digit",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_12: Optional[str] = Field(
        default=None,
        max_length=3,
        validation_alias=AliasChoices(
            "ppn_12",
            "check_digit_scheme",
            "PPN.12",
        ),
        serialization_alias="PPN.12",
        title="Check Digit Scheme",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_13: Optional[str] = Field(
        default=None,
        max_length=5,
        validation_alias=AliasChoices(
            "ppn_13",
            "identifier_type_code",
            "PPN.13",
        ),
        serialization_alias="PPN.13",
        title="Identifier Type Code",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_14: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ppn_14",
            "assigning_facility",
            "PPN.14",
        ),
        serialization_alias="PPN.14",
        title="Assigning Facility",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_15: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "ppn_15",
            "date_time_action_performed",
            "PPN.15",
        ),
        serialization_alias="PPN.15",
        title="Date/Time Action Performed",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_16: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "ppn_16",
            "name_representation_code",
            "PPN.16",
        ),
        serialization_alias="PPN.16",
        title="Name Representation Code",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_17: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ppn_17",
            "name_context",
            "PPN.17",
        ),
        serialization_alias="PPN.17",
        title="Name Context",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_18: Optional[DR] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ppn_18",
            "name_validity_range",
            "PPN.18",
        ),
        serialization_alias="PPN.18",
        title="Name Validity Range",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'DR', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_19: Optional[str] = Field(
        default=None,
        max_length=1,
        validation_alias=AliasChoices(
            "ppn_19",
            "name_assembly_order",
            "PPN.19",
        ),
        serialization_alias="PPN.19",
        title="Name Assembly Order",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_20: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "ppn_20",
            "effective_date",
            "PPN.20",
        ),
        serialization_alias="PPN.20",
        title="Effective Date",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_21: Optional[str] = Field(
        default=None,
        max_length=24,
        validation_alias=AliasChoices(
            "ppn_21",
            "expiration_date",
            "PPN.21",
        ),
        serialization_alias="PPN.21",
        title="Expiration Date",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'DTM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_22: Optional[str] = Field(
        default=None,
        max_length=199,
        validation_alias=AliasChoices(
            "ppn_22",
            "professional_suffix",
            "PPN.22",
        ),
        serialization_alias="PPN.22",
        title="Professional Suffix",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_23: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ppn_23",
            "assigning_jurisdiction",
            "PPN.23",
        ),
        serialization_alias="PPN.23",
        title="Assigning Jurisdiction",
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    ppn_24: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "ppn_24",
            "assigning_agency_or_department",
            "PPN.24",
        ),
        serialization_alias="PPN.24",
        title="Assigning Agency or Department",
        json_schema_extra={"hl7_position": 24, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("ppn_15", "ppn_20", "ppn_21", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    model_config = ConfigDict(populate_by_name=True)
