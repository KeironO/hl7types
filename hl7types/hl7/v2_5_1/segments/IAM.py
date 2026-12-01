"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: IAM
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, field_validator
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE
from ..datatypes.CNE import CNE
from ..datatypes.EI import EI
from ..datatypes.TS import TS
from ..datatypes.XCN import XCN
from ..datatypes.XON import XON
from ..datatypes.XPN import XPN

_RE_SI = re.compile(r'\d*')
_RE_DT = re.compile(r'(\d{4}([01]\d(\d{2})?)?)?')


class IAM(HL7Segment):
    """Patient Adverse Reaction Information (S3.4.7).

    Attributes
    ----------
    iam_1 : str
        IAM.1 - Set ID - IAM (SI) R S3.4.7.1

    iam_2 : CE | None
        IAM.2 - Allergen Type Code (CE) O S3.4.6.2 | 0127 - Allergen Type

    iam_3 : CE
        IAM.3 - Allergen Code/Mnemonic/Description (CE) R S3.4.6.3

    iam_4 : CE | None
        IAM.4 - Allergy Severity Code (CE) O S3.4.6.4 | 0128 - Allergy Severity

    iam_5 : list[str] | None
        IAM.5 - Allergy Reaction Code (ST) O rep S3.4.6.5

    iam_6 : CNE
        IAM.6 - Allergy Action Code (CNE) R S3.4.7.6 | 0323 - Action Code

    iam_7 : EI | None
        IAM.7 - Allergy Unique Identifier (EI) C S3.4.7.7

    iam_8 : str | None
        IAM.8 - Action Reason (ST) O S3.4.7.8

    iam_9 : CE | None
        IAM.9 - Sensitivity to Causative Agent Code (CE) O S3.4.7.9 | 0436 - Sensitivity to Causative Agent Code

    iam_10 : CE | None
        IAM.10 - Allergen Group Code/Mnemonic/Description (CE) O S3.4.7.10

    iam_11 : str | None
        IAM.11 - Onset Date (DT) O S3.4.7.11

    iam_12 : str | None
        IAM.12 - Onset Date Text (ST) O S3.4.7.12

    iam_13 : TS | None
        IAM.13 - Reported Date/Time (TS) O S3.4.7.13

    iam_14 : XPN | None
        IAM.14 - Reported By (XPN) O S3.4.7.14

    iam_15 : CE | None
        IAM.15 - Relationship to Patient Code (CE) O S3.4.7.15 | 0063 - Relationship

    iam_16 : CE | None
        IAM.16 - Alert Device Code (CE) O S3.4.7.16 | 0437 - Alert Device Code

    iam_17 : CE | None
        IAM.17 - Allergy Clinical Status Code (CE) O S3.4.7.17 | 0438 - Allergy Clinical Status

    iam_18 : XCN | None
        IAM.18 - Statused by Person (XCN) O S3.4.7.18

    iam_19 : XON | None
        IAM.19 - Statused by Organization (XON) O S3.4.7.19

    iam_20 : TS | None
        IAM.20 - Statused at Date/Time (TS) O S3.4.7.20
    """

    segment_id = 'IAM'
    version = '2.5.1'

    iam_1: str = Field(
        validation_alias=AliasChoices(
            "iam_1",
            "set_id_iam",
            "IAM.1",
        ),
        serialization_alias="IAM.1",
        title="Set ID - IAM",
        description="R | Item #01612 | LEN:4",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'SI', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    iam_2: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_2",
            "allergen_type_code",
            "IAM.2",
        ),
        serialization_alias="IAM.2",
        title="Allergen Type Code",
        description="O | Item #00204 | Table 0127 - Allergen Type",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_3: CE = Field(
        validation_alias=AliasChoices(
            "iam_3",
            "allergen_code_mnemonic_description",
            "IAM.3",
        ),
        serialization_alias="IAM.3",
        title="Allergen Code/Mnemonic/Description",
        description="R | Item #00205",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'CE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    iam_4: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_4",
            "allergy_severity_code",
            "IAM.4",
        ),
        serialization_alias="IAM.4",
        title="Allergy Severity Code",
        description="O | Item #00206 | Table 0128 - Allergy Severity",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_5: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_5",
            "allergy_reaction_code",
            "IAM.5",
        ),
        serialization_alias="IAM.5",
        title="Allergy Reaction Code",
        description="O | Item #00207 | LEN:15",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    iam_6: CNE = Field(
        validation_alias=AliasChoices(
            "iam_6",
            "allergy_action_code",
            "IAM.6",
        ),
        serialization_alias="IAM.6",
        title="Allergy Action Code",
        description="R | Item #01551 | Table 0323 - Action Code",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CNE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    iam_7: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_7",
            "allergy_unique_identifier",
            "IAM.7",
        ),
        serialization_alias="IAM.7",
        title="Allergy Unique Identifier",
        description="C | Item #01552",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_8",
            "action_reason",
            "IAM.8",
        ),
        serialization_alias="IAM.8",
        title="Action Reason",
        description="O | Item #01553 | LEN:60",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_9: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_9",
            "sensitivity_to_causative_agent_code",
            "IAM.9",
        ),
        serialization_alias="IAM.9",
        title="Sensitivity to Causative Agent Code",
        description=(
            "O | Item #01554 | Table 0436 - Sensitivity to Causative Agent Code"
        ),
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_10: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_10",
            "allergen_group_code_mnemonic_description",
            "IAM.10",
        ),
        serialization_alias="IAM.10",
        title="Allergen Group Code/Mnemonic/Description",
        description="O | Item #01555",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_11: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_11",
            "onset_date",
            "IAM.11",
        ),
        serialization_alias="IAM.11",
        title="Onset Date",
        description="O | Item #01556 | LEN:8",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'DT', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_12: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_12",
            "onset_date_text",
            "IAM.12",
        ),
        serialization_alias="IAM.12",
        title="Onset Date Text",
        description="O | Item #01557 | LEN:60",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_13: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_13",
            "reported_date_time",
            "IAM.13",
        ),
        serialization_alias="IAM.13",
        title="Reported Date/Time",
        description="O | Item #01558",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_14: Optional[XPN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_14",
            "reported_by",
            "IAM.14",
        ),
        serialization_alias="IAM.14",
        title="Reported By",
        description="O | Item #01559",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'XPN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_15: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_15",
            "relationship_to_patient_code",
            "IAM.15",
        ),
        serialization_alias="IAM.15",
        title="Relationship to Patient Code",
        description="O | Item #01560 | Table 0063 - Relationship",
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_16: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_16",
            "alert_device_code",
            "IAM.16",
        ),
        serialization_alias="IAM.16",
        title="Alert Device Code",
        description="O | Item #01561 | Table 0437 - Alert Device Code",
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_17: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_17",
            "allergy_clinical_status_code",
            "IAM.17",
        ),
        serialization_alias="IAM.17",
        title="Allergy Clinical Status Code",
        description="O | Item #01562 | Table 0438 - Allergy Clinical Status",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_18: Optional[XCN] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_18",
            "statused_by_person",
            "IAM.18",
        ),
        serialization_alias="IAM.18",
        title="Statused by Person",
        description="O | Item #01563",
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'XCN', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_19: Optional[XON] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_19",
            "statused_by_organization",
            "IAM.19",
        ),
        serialization_alias="IAM.19",
        title="Statused by Organization",
        description="O | Item #01564",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'XON', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    iam_20: Optional[TS] = Field(
        default=None,
        validation_alias=AliasChoices(
            "iam_20",
            "statused_at_date_time",
            "IAM.20",
        ),
        serialization_alias="IAM.20",
        title="Statused at Date/Time",
        description="O | Item #01565",
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'TS', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("iam_1", mode='before')
    @classmethod
    def _validate_si(cls, v: str) -> str:
        if not _RE_SI.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a non-negative integer")
        return v

    @field_validator("iam_11", mode='before')
    @classmethod
    def _validate_dt(cls, v: str) -> str:
        if not _RE_DT.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or a valid HL7 date (YYYY[MM[DD]])")
        return v

    model_config = ConfigDict(populate_by_name=True)
