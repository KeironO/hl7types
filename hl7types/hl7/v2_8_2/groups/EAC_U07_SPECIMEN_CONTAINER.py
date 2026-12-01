"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EAC_U07.SPECIMEN_CONTAINER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.SAC import SAC
from ..segments.SPM import SPM

_OBR = OBR
_SAC = SAC
_SPM = SPM


class EAC_U07_SPECIMEN_CONTAINER(HL7Group):
    """HL7 v2 EAC_U07.SPECIMEN_CONTAINER group.

    Attributes:
        SAC (SAC): Specimen Container detail, required
        OBR (Optional[List[OBR]]): Observation Request, optional
        SPM (Optional[List[SPM]]): Specimen, optional
    """

    group_name = 'EAC_U07.SPECIMEN_CONTAINER'
    version = '2.8.2'
    declared_members = (
        Member('SAC', _SAC, 1, 1, 1, 'segment'),
        Member('OBR', _OBR, 2, 0, None, 'segment'),
        Member('SPM', _SPM, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SAC', _SAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('OBR', _OBR, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('SPM', _SPM, 3, 0, None, 'segment')),
        )),
    )

    SAC: _SAC = Field(
        title="SAC",
        description="Specimen Container detail",
    )

    OBR: Optional[List[_OBR]] = Field(
        default=None,
        title="OBR",
        description="Observation Request",
    )

    SPM: Optional[List[_SPM]] = Field(
        default=None,
        title="SPM",
        description="Specimen",
    )

    model_config = ConfigDict(populate_by_name=True)
