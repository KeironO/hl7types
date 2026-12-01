"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: OUL_R21.CONTAINER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBX import OBX
from ..segments.SAC import SAC
from ..segments.SID import SID

_OBX = OBX
_SAC = SAC
_SID = SID


class OUL_R21_CONTAINER(HL7Group):
    """HL7 v2 OUL_R21.CONTAINER group.

    Attributes:
        SAC (SAC): Specimen and container detail, required
        SID (Optional[SID]): Substance Identifier, optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
    """

    group_name = 'OUL_R21.CONTAINER'
    version = '2.4'
    declared_members = (
        Member('SAC', _SAC, 1, 1, 1, 'segment'),
        Member('SID', _SID, 2, 0, 1, 'segment'),
        Member('OBX', _OBX, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SAC', _SAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('SID', _SID, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('OBX', _OBX, 3, 0, None, 'segment')),
        )),
    )

    SAC: _SAC = Field(
        title="SAC",
        description="Specimen and container detail",
    )

    SID: Optional[_SID] = Field(
        default=None,
        title="SID",
        description="Substance Identifier",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
