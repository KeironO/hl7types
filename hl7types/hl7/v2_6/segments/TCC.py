"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: TCC
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.EI import EI
from ..datatypes.SN import SN
from ..datatypes.SPS import SPS

_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class TCC(HL7Segment):
    """Test Code Configuration (S13.4.9).

    Attributes
    ----------
    tcc_1 : CWE
        TCC.1 - Universal Service Identifier (CWE) R S10.6.4.3

    tcc_2 : EI
        TCC.2 - Equipment Test Application Identifier (EI) R S13.4.9.2

    tcc_3 : SPS | None
        TCC.3 - Specimen Source (SPS) O S13.4.9.3

    tcc_4 : SN | None
        TCC.4 - Auto-Dilution Factor Default (SN) O S13.4.9.4

    tcc_5 : SN | None
        TCC.5 - Rerun Dilution Factor Default (SN) O S13.4.9.5

    tcc_6 : SN | None
        TCC.6 - Pre-Dilution Factor Default (SN) O S13.4.9.6

    tcc_7 : SN | None
        TCC.7 - Endogenous Content of Pre-Dilution Diluent (SN) O S13.4.10.5

    tcc_8 : str | None
        TCC.8 - Inventory Limits Warning Level (NM) O S13.4.9.8

    tcc_9 : str | None
        TCC.9 - Automatic Rerun Allowed (ID) O S13.4.9.9 | 0136 - Yes/no indicator

    tcc_10 : str | None
        TCC.10 - Automatic Repeat Allowed (ID) O S13.4.10.6 | 0136 - Yes/no indicator

    tcc_11 : str | None
        TCC.11 - Automatic Reflex Allowed (ID) O S13.4.9.11 | 0136 - Yes/no indicator

    tcc_12 : SN | None
        TCC.12 - Equipment Dynamic Range (SN) O S13.4.9.12

    tcc_13 : CWE | None
        TCC.13 - Units (CWE) O S7.4.2.6 | 9999 - no table for CE

    tcc_14 : CWE | None
        TCC.14 - Processing Type (CWE) O S13.4.9.14 | 0388 - Processing type
    """

    segment_id = 'TCC'
    version = '2.6'

    tcc_1: CWE = Field(
        validation_alias=AliasChoices(
            "tcc_1",
            "universal_service_identifier",
            "TCC.1",
        ),
        serialization_alias="TCC.1",
        title="Universal Service Identifier",
        description="R | Item #00238",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    tcc_2: EI = Field(
        validation_alias=AliasChoices(
            "tcc_2",
            "equipment_test_application_identifier",
            "TCC.2",
        ),
        serialization_alias="TCC.2",
        title="Equipment Test Application Identifier",
        description="R | Item #01408",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'EI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    tcc_3: Optional[SPS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_3",
            "specimen_source",
            "TCC.3",
        ),
        serialization_alias="TCC.3",
        title="Specimen Source",
        description="O | Item #00249",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'SPS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_4: Optional[SN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_4",
            "auto_dilution_factor_default",
            "TCC.4",
        ),
        serialization_alias="TCC.4",
        title="Auto-Dilution Factor Default",
        description="O | Item #01410",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'SN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_5: Optional[SN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_5",
            "rerun_dilution_factor_default",
            "TCC.5",
        ),
        serialization_alias="TCC.5",
        title="Rerun Dilution Factor Default",
        description="O | Item #01411",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'SN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_6: Optional[SN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_6",
            "pre_dilution_factor_default",
            "TCC.6",
        ),
        serialization_alias="TCC.6",
        title="Pre-Dilution Factor Default",
        description="O | Item #01412",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'SN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_7: Optional[SN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_7",
            "endogenous_content_of_pre_dilution_diluent",
            "TCC.7",
        ),
        serialization_alias="TCC.7",
        title="Endogenous Content of Pre-Dilution Diluent",
        description="O | Item #01413",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'SN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_8",
            "inventory_limits_warning_level",
            "TCC.8",
        ),
        serialization_alias="TCC.8",
        title="Inventory Limits Warning Level",
        description="O | Item #01414 | LEN:10",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_9: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_9",
            "automatic_rerun_allowed",
            "TCC.9",
        ),
        serialization_alias="TCC.9",
        title="Automatic Rerun Allowed",
        description="O | Item #01415 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_10: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_10",
            "automatic_repeat_allowed",
            "TCC.10",
        ),
        serialization_alias="TCC.10",
        title="Automatic Repeat Allowed",
        description="O | Item #01416 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_11",
            "automatic_reflex_allowed",
            "TCC.11",
        ),
        serialization_alias="TCC.11",
        title="Automatic Reflex Allowed",
        description="O | Item #01417 | Table 0136 - Yes/no indicator | LEN:1",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_12: Optional[SN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_12",
            "equipment_dynamic_range",
            "TCC.12",
        ),
        serialization_alias="TCC.12",
        title="Equipment Dynamic Range",
        description="O | Item #01418",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'SN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_13: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_13",
            "units",
            "TCC.13",
        ),
        serialization_alias="TCC.13",
        title="Units",
        description="O | Item #00574 | Table 9999 - no table for CE",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    tcc_14: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "tcc_14",
            "processing_type",
            "TCC.14",
        ),
        serialization_alias="TCC.14",
        title="Processing Type",
        description="O | Item #01419 | Table 0388 - Processing type",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("tcc_8", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
