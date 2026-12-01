"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: LCH
Type: Segment
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Segment

from ..datatypes.CWE import CWE
from ..datatypes.EI import EI
from ..datatypes.PL import PL


class LCH(HL7Segment):
    """Location Characteristic (S8.9.3).

    Attributes
    ----------
    lch_1 : PL
        LCH.1 - Primary Key Value - LCH (PL) R S8.9.3.1

    lch_2 : str | None
        LCH.2 - Segment Action Code (ID) O S10.6.3.2 | 0206 - Segment Action Code

    lch_3 : EI | None
        LCH.3 - Segment Unique Key (EI) O S8.9.3.3

    lch_4 : CWE
        LCH.4 - Location Characteristic ID (CWE) R S8.9.3.4 | 0324 - Location Characteristic ID

    lch_5 : CWE
        LCH.5 - Location Characteristic Value - LCH (CWE) R S8.9.3.5 | 0136 - Yes/no Indicator
    """

    segment_id = 'LCH'
    version = '2.8.1'

    lch_1: PL = Field(
        validation_alias=AliasChoices(
            "lch_1",
            "primary_key_value_lch",
            "LCH.1",
        ),
        serialization_alias="LCH.1",
        title="Primary Key Value - LCH",
        description="R | Item #01305",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'PL', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    lch_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "lch_2",
            "segment_action_code",
            "LCH.2",
        ),
        serialization_alias="LCH.2",
        title="Segment Action Code",
        description=(
            "O | Item #00763 | Table 0206 - Segment Action Code | LEN:1"
        ),
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ID', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    lch_3: Optional[EI] = Field(
        default=None,
        validation_alias=AliasChoices(
            "lch_3",
            "segment_unique_key",
            "LCH.3",
        ),
        serialization_alias="LCH.3",
        title="Segment Unique Key",
        description="O | Item #00764",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'EI', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    lch_4: CWE = Field(
        validation_alias=AliasChoices(
            "lch_4",
            "location_characteristic_id",
            "LCH.4",
        ),
        serialization_alias="LCH.4",
        title="Location Characteristic ID",
        description="R | Item #01295 | Table 0324 - Location Characteristic ID",
        json_schema_extra={"hl7_position": 4, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    lch_5: CWE = Field(
        validation_alias=AliasChoices(
            "lch_5",
            "location_characteristic_value_lch",
            "LCH.5",
        ),
        serialization_alias="LCH.5",
        title="Location Characteristic Value - LCH",
        description="R | Item #01294 | Table 0136 - Yes/no Indicator",
        json_schema_extra={"hl7_position": 5, "hl7_datatype": 'CWE', "hl7_min_occurs": 1, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
