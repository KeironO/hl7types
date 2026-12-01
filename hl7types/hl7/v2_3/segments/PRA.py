"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: PRA
Type: Segment
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CE import CE


class PRA(HL7Segment):
    """Practitioner detail segment (S8.6.3).

    Attributes
    ----------
    pra_1 : str
        PRA.1 - PRA - Primary Key Value (ST) R S8.6.3.1

    pra_2 : list[CE] | None
        PRA.2 - Practioner Group (CE) O rep S8.6.3.2

    pra_3 : list[str] | None
        PRA.3 - Practioner Category (ID) O rep S8.6.3.3

    pra_4 : str | None
        PRA.4 - Provider Billing (ID) O S8.6.3.4 | 0186 - Practioner Category

    pra_5 : list[str] | None
        PRA.5 - Specialty (CM) O rep S8.6.3.5 | 0187 - Provider Billing

    pra_6 : list[str] | None
        PRA.6 - Practitioner ID Numbers (CM) O rep S8.6.3.6

    pra_7 : list[str] | None
        PRA.7 - Privileges (CM) O rep S8.6.3.7
    """

    segment_id = 'PRA'
    version = '2.3'

    pra_1: str = Field(
        validation_alias=AliasChoices(
            "pra_1",
            "pra_primary_key_value",
            "PRA.1",
        ),
        serialization_alias="PRA.1",
        title="PRA - Primary Key Value",
        description="R | Item #00685 | LEN:20",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    pra_2: Optional[List[CE]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pra_2",
            "practioner_group",
            "PRA.2",
        ),
        serialization_alias="PRA.2",
        title="Practioner Group",
        description="O | Item #00686",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pra_3: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pra_3",
            "practioner_category",
            "PRA.3",
        ),
        serialization_alias="PRA.3",
        title="Practioner Category",
        description="O | Item #00687 | LEN:3",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pra_4: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pra_4",
            "provider_billing",
            "PRA.4",
        ),
        serialization_alias="PRA.4",
        title="Provider Billing",
        description=(
            "O | Item #00688 | Table 0186 - Practioner Category | LEN:1"
        ),
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    pra_5: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pra_5",
            "specialty",
            "PRA.5",
        ),
        serialization_alias="PRA.5",
        title="Specialty",
        description="O | Item #00689 | Table 0187 - Provider Billing",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pra_6: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pra_6",
            "practitioner_id_numbers",
            "PRA.6",
        ),
        serialization_alias="PRA.6",
        title="Practitioner ID Numbers",
        description="O | Item #00690",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    pra_7: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "pra_7",
            "privileges",
            "PRA.7",
        ),
        serialization_alias="PRA.7",
        title="Privileges",
        description="O | Item #00691",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'CM', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    model_config = ConfigDict(populate_by_name=True)
