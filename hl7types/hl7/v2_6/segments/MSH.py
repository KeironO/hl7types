"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: MSH
Type: Segment
"""
from __future__ import annotations

import re

from typing import Optional, List
from pydantic import AliasChoices, ConfigDict, Field, ValidationInfo, field_validator
from hl7types.hl7._validators import _apply_dt_fallback
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.EI import EI
from ..datatypes.HD import HD
from ..datatypes.MSG import MSG
from ..datatypes.PT import PT
from ..datatypes.VID import VID
from ..datatypes.XON import XON

_RE_DTM = re.compile(r'(\d{4}([01]\d(\d{2}([012]\d([0-5]\d([0-5]\d(\.\d(\d(\d(\d)?)?)?)?)?)?)?)?)?)?([+\-]\d{4})?')
_RE_NM = re.compile(r'(\+|\-)?\d*\.?\d*')


class MSH(HL7Segment):
    """Message Header (S2.14.9).

    Attributes
    ----------
    msh_1 : str
        MSH.1 - Field Separator (ST) R S2.14.9.1

    msh_2 : str
        MSH.2 - Encoding Characters (ST) R S2.14.9.2

    msh_3 : HD | None
        MSH.3 - Sending Application (HD) O S2.14.9.3 | 0361 - Application

    msh_4 : HD | None
        MSH.4 - Sending Facility (HD) O S2.14.9.4 | 0362 - Facility

    msh_5 : HD | None
        MSH.5 - Receiving Application (HD) O S2.14.9.5 | 0361 - Application

    msh_6 : HD | None
        MSH.6 - Receiving Facility (HD) O S2.14.9.6 | 0362 - Facility

    msh_7 : str
        MSH.7 - Date/Time of Message (DTM) R S2.14.9.7

    msh_8 : str | None
        MSH.8 - Security (ST) O S2.14.9.8

    msh_9 : MSG
        MSH.9 - Message Type (MSG) R S2.14.9.9

    msh_10 : str
        MSH.10 - Message Control ID (ST) R S2.14.8.2

    msh_11 : PT
        MSH.11 - Processing ID (PT) R S2.14.9.11

    msh_12 : VID
        MSH.12 - Version ID (VID) R S2.14.9.12

    msh_13 : str | None
        MSH.13 - Sequence Number (NM) O S2.14.9.13

    msh_14 : str | None
        MSH.14 - Continuation Pointer (ST) O S2.14.4.1

    msh_15 : str | None
        MSH.15 - Accept Acknowledgment Type (ID) O S2.14.9.15 | 0155 - Accept/application acknowledgment conditions

    msh_16 : str | None
        MSH.16 - Application Acknowledgment Type (ID) O S2.14.9.16 | 0155 - Accept/application acknowledgment conditions

    msh_17 : str | None
        MSH.17 - Country Code (ID) O S2.14.9.17 | 0399 - Country code

    msh_18 : list[str] | None
        MSH.18 - Character Set (ID) O rep S2.14.9.18 | 0211 - Alternate character sets

    msh_19 : CWE | None
        MSH.19 - Principal Language Of Message (CWE) O S2.14.9.19

    msh_20 : str | None
        MSH.20 - Alternate Character Set Handling Scheme (ID) O S2.14.9.20 | 0356 - Alternate character set handling scheme

    msh_21 : list[EI] | None
        MSH.21 - Message Profile Identifier (EI) O rep S2.14.9.21

    msh_22 : XON | None
        MSH.22 - Sending Responsible Organization (XON) O S2.14.9.22

    msh_23 : XON | None
        MSH.23 - Receiving Responsible Organization (XON) O S2.14.9.23

    msh_24 : HD | None
        MSH.24 - Sending Network Address (HD) O S2.14.9.24

    msh_25 : HD | None
        MSH.25 - Receiving Network Address (HD) O S2.14.9.25
    """

    segment_id = 'MSH'
    version = '2.6'

    msh_1: str = Field(
        default="|",
        validation_alias=AliasChoices(
            "msh_1",
            "field_separator",
            "MSH.1",
        ),
        serialization_alias="MSH.1",
        title="Field Separator",
        description="R | Item #00001 | LEN:1",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msh_2: str = Field(
        default="^~\\&",
        validation_alias=AliasChoices(
            "msh_2",
            "encoding_characters",
            "MSH.2",
        ),
        serialization_alias="MSH.2",
        title="Encoding Characters",
        description="R | Item #00002 | LEN:4",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msh_3: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_3",
            "sending_application",
            "MSH.3",
        ),
        serialization_alias="MSH.3",
        title="Sending Application",
        description="O | Item #00003 | Table 0361 - Application",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_4: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_4",
            "sending_facility",
            "MSH.4",
        ),
        serialization_alias="MSH.4",
        title="Sending Facility",
        description="O | Item #00004 | Table 0362 - Facility",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_5: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_5",
            "receiving_application",
            "MSH.5",
        ),
        serialization_alias="MSH.5",
        title="Receiving Application",
        description="O | Item #00005 | Table 0361 - Application",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_6: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_6",
            "receiving_facility",
            "MSH.6",
        ),
        serialization_alias="MSH.6",
        title="Receiving Facility",
        description="O | Item #00006 | Table 0362 - Facility",
        json_schema_extra={"hl7_position": 6, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_7: str = Field(
        validation_alias=AliasChoices(
            "msh_7",
            "date_time_of_message",
            "MSH.7",
        ),
        serialization_alias="MSH.7",
        title="Date/Time of Message",
        description="R | Item #00007 | LEN:24",
        json_schema_extra={"hl7_position": 7, "hl7_datatype": 'DTM', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msh_8: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_8",
            "security",
            "MSH.8",
        ),
        serialization_alias="MSH.8",
        title="Security",
        description="O | Item #00008 | LEN:40",
        json_schema_extra={"hl7_position": 8, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_9: MSG = Field(
        validation_alias=AliasChoices(
            "msh_9",
            "message_type",
            "MSH.9",
        ),
        serialization_alias="MSH.9",
        title="Message Type",
        description="R | Item #00009",
        json_schema_extra={"hl7_position": 9, "hl7_datatype": 'MSG', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msh_10: str = Field(
        validation_alias=AliasChoices(
            "msh_10",
            "message_control_id",
            "MSH.10",
        ),
        serialization_alias="MSH.10",
        title="Message Control ID",
        description="R | Item #00010 | LEN:199",
        json_schema_extra={"hl7_position": 10, "hl7_datatype": 'ST', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msh_11: PT = Field(
        validation_alias=AliasChoices(
            "msh_11",
            "processing_id",
            "MSH.11",
        ),
        serialization_alias="MSH.11",
        title="Processing ID",
        description="R | Item #00011",
        json_schema_extra={"hl7_position": 11, "hl7_datatype": 'PT', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msh_12: VID = Field(
        validation_alias=AliasChoices(
            "msh_12",
            "version_id",
            "MSH.12",
        ),
        serialization_alias="MSH.12",
        title="Version ID",
        description="R | Item #00012",
        json_schema_extra={"hl7_position": 12, "hl7_datatype": 'VID', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    msh_13: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_13",
            "sequence_number",
            "MSH.13",
        ),
        serialization_alias="MSH.13",
        title="Sequence Number",
        description="O | Item #00013 | LEN:15",
        json_schema_extra={"hl7_position": 13, "hl7_datatype": 'NM', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_14: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_14",
            "continuation_pointer",
            "MSH.14",
        ),
        serialization_alias="MSH.14",
        title="Continuation Pointer",
        description="O | Item #00014 | LEN:180",
        json_schema_extra={"hl7_position": 14, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_15: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_15",
            "accept_acknowledgment_type",
            "MSH.15",
        ),
        serialization_alias="MSH.15",
        title="Accept Acknowledgment Type",
        description=(
            "O | Item #00015 | Table 0155 - Accept/application acknowledgment "
            "conditions | LEN:2"
        ),
        json_schema_extra={"hl7_position": 15, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_16: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_16",
            "application_acknowledgment_type",
            "MSH.16",
        ),
        serialization_alias="MSH.16",
        title="Application Acknowledgment Type",
        description=(
            "O | Item #00016 | Table 0155 - Accept/application acknowledgment "
            "conditions | LEN:2"
        ),
        json_schema_extra={"hl7_position": 16, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_17: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_17",
            "country_code",
            "MSH.17",
        ),
        serialization_alias="MSH.17",
        title="Country Code",
        description="O | Item #00017 | Table 0399 - Country code | LEN:3",
        json_schema_extra={"hl7_position": 17, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_18: Optional[List[str]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_18",
            "character_set",
            "MSH.18",
        ),
        serialization_alias="MSH.18",
        title="Character Set",
        description=(
            "O | Item #00692 | Table 0211 - Alternate character sets | LEN:16"
        ),
        json_schema_extra={"hl7_position": 18, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    msh_19: Optional[CWE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_19",
            "principal_language_of_message",
            "MSH.19",
        ),
        serialization_alias="MSH.19",
        title="Principal Language Of Message",
        description="O | Item #00693",
        json_schema_extra={"hl7_position": 19, "hl7_datatype": 'CWE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_20: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_20",
            "alternate_character_set_handling_scheme",
            "MSH.20",
        ),
        serialization_alias="MSH.20",
        title="Alternate Character Set Handling Scheme",
        description=(
            "O | Item #01317 | Table 0356 - Alternate character set handling "
            "scheme | LEN:20"
        ),
        json_schema_extra={"hl7_position": 20, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_21: Optional[List[EI]] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_21",
            "message_profile_identifier",
            "MSH.21",
        ),
        serialization_alias="MSH.21",
        title="Message Profile Identifier",
        description="O | Item #01598",
        json_schema_extra={"hl7_position": 21, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": None},
    )

    msh_22: Optional[XON] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_22",
            "sending_responsible_organization",
            "MSH.22",
        ),
        serialization_alias="MSH.22",
        title="Sending Responsible Organization",
        description="O | Item #01823",
        json_schema_extra={"hl7_position": 22, "hl7_datatype": 'XON', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_23: Optional[XON] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_23",
            "receiving_responsible_organization",
            "MSH.23",
        ),
        serialization_alias="MSH.23",
        title="Receiving Responsible Organization",
        description="O | Item #01824",
        json_schema_extra={"hl7_position": 23, "hl7_datatype": 'XON', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_24: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_24",
            "sending_network_address",
            "MSH.24",
        ),
        serialization_alias="MSH.24",
        title="Sending Network Address",
        description="O | Item #01825",
        json_schema_extra={"hl7_position": 24, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    msh_25: Optional[HD] = Field(
        default=None,
        validation_alias=AliasChoices(
            "msh_25",
            "receiving_network_address",
            "MSH.25",
        ),
        serialization_alias="MSH.25",
        title="Receiving Network Address",
        description="O | Item #01826",
        json_schema_extra={"hl7_position": 25, "hl7_datatype": 'HD', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    @field_validator("msh_7", mode='before')
    @classmethod
    def _validate_dtm(cls, v: str, info: ValidationInfo) -> str:
        if _RE_DTM.fullmatch(v or ''):
            return v
        ctx: dict[str, object] = info.context or {}
        from typing import cast, Callable
        return _apply_dt_fallback(v, parser=cast(Callable[[str], str] | None, ctx.get("dtm_parser")), datatype="DTM", field_path="TS.1")

    @field_validator("msh_13", mode='before')
    @classmethod
    def _validate_nm(cls, v: str) -> str:
        if not _RE_NM.fullmatch(v or ''):
            raise ValueError(f"{v!r} is not empty or numeric")
        return v

    model_config = ConfigDict(populate_by_name=True)
