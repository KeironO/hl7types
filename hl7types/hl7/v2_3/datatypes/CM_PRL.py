"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: CM_PRL
Type: Datatype
"""
from __future__ import annotations

from typing import Optional
from pydantic import AliasChoices, ConfigDict, Field
from hl7types.hl7 import HL7Composite

from .CE import CE


class CM_PRL(HL7Composite):
    """Parent result link.

    Attributes
    ----------
    cm_prl_1 : CE | None
        CM_PRL.1 (opt) - OBX-3 observation identifier of parent result (CE)

    cm_prl_2 : str | None
        CM_PRL.2 (opt) - OBX-4 sub-ID of parent result (ST)

    cm_prl_3 : str | None
        CM_PRL.3 (opt) - part of OBX-5 observation result from parent (TX)
    """

    datatype_id = 'CM_PRL'
    version = '2.3'

    cm_prl_1: Optional[CE] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_prl_1",
            "obx_3_observation_identifier_of_parent_result",
            "CM_PRL.1",
        ),
        serialization_alias="CM_PRL.1",
        title="OBX-3 observation identifier of parent result",
        json_schema_extra={"hl7_position": 1, "hl7_datatype": 'CE', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_prl_2: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_prl_2",
            "obx_4_sub_id_of_parent_result",
            "CM_PRL.2",
        ),
        serialization_alias="CM_PRL.2",
        title="OBX-4 sub-ID of parent result",
        json_schema_extra={"hl7_position": 2, "hl7_datatype": 'ST', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    cm_prl_3: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices(
            "cm_prl_3",
            "part_of_obx_5_observation_result_from_parent",
            "CM_PRL.3",
        ),
        serialization_alias="CM_PRL.3",
        title="part of OBX-5 observation result from parent",
        json_schema_extra={"hl7_position": 3, "hl7_datatype": 'TX', "hl7_min_occurs": 0, "hl7_max_occurs": 1},
    )

    model_config = ConfigDict(populate_by_name=True)
