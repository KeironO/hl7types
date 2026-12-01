"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: SSU_U03.SPECIMEN
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBX import OBX
from ..segments.SPM import SPM

_OBX = OBX
_SPM = SPM


class SSU_U03_SPECIMEN(HL7Group):
    """HL7 v2 SSU_U03.SPECIMEN group.

    Attributes:
        SPM (SPM): Specimen, required
        OBX (Optional[List[OBX]]): Observation/Result, optional
    """

    group_name = 'SSU_U03.SPECIMEN'
    version = '2.7.1'
    declared_members = (
        Member('SPM', _SPM, 1, 1, 1, 'segment'),
        Member('OBX', _OBX, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SPM', _SPM, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('OBX', _OBX, 2, 0, None, 'segment')),
        )),
    )

    SPM: _SPM = Field(
        title="SPM",
        description="Specimen",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
