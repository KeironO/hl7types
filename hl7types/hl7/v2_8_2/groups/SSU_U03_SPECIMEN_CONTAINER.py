"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: SSU_U03.SPECIMEN_CONTAINER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.SAC import SAC

from .SSU_U03_SPECIMEN import SSU_U03_SPECIMEN

_NTE = NTE
_OBX = OBX
_SAC = SAC
_SSU_U03_SPECIMEN = SSU_U03_SPECIMEN


class SSU_U03_SPECIMEN_CONTAINER(HL7Group):
    """HL7 v2 SSU_U03.SPECIMEN_CONTAINER group.

    Attributes:
        SAC (SAC): Specimen Container detail, required
        OBX (Optional[List[OBX]]): Observation/Result, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        SPECIMEN (Optional[List[SSU_U03_SPECIMEN]]): optional
    """

    group_name = 'SSU_U03.SPECIMEN_CONTAINER'
    version = '2.8.2'
    declared_members = (
        Member('SAC', _SAC, 1, 1, 1, 'segment'),
        Member('OBX', _OBX, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('SPECIMEN', _SSU_U03_SPECIMEN, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SAC', _SAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('OBX', _OBX, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('SPECIMEN', _SSU_U03_SPECIMEN, 4, 0, None, 'group')),
        )),
    )

    SAC: _SAC = Field(
        title="SAC",
        description="Specimen Container detail",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    SPECIMEN: Optional[List[_SSU_U03_SPECIMEN]] = Field(
        default=None,
        title="SPECIMEN",
    )

    model_config = ConfigDict(populate_by_name=True)
