"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OMG_O19.CONTAINER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SAC import SAC

from .OMG_O19_CONTAINER_OBSERVATION import OMG_O19_CONTAINER_OBSERVATION

_OMG_O19_CONTAINER_OBSERVATION = OMG_O19_CONTAINER_OBSERVATION
_SAC = SAC


class OMG_O19_CONTAINER(HL7Group):
    """HL7 v2 OMG_O19.CONTAINER group.

    Attributes:
        SAC (SAC): Specimen Container detail, required
        CONTAINER_OBSERVATION (Optional[List[OMG_O19_CONTAINER_OBSERVATION]]): optional
    """

    group_name = 'OMG_O19.CONTAINER'
    version = '2.8.2'
    declared_members = (
        Member('SAC', _SAC, 1, 1, 1, 'segment'),
        Member('CONTAINER_OBSERVATION', _OMG_O19_CONTAINER_OBSERVATION, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SAC', _SAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('CONTAINER_OBSERVATION', _OMG_O19_CONTAINER_OBSERVATION, 2, 0, None, 'group')),
        )),
    )

    SAC: _SAC = Field(
        title="SAC",
        description="Specimen Container detail",
    )

    CONTAINER_OBSERVATION: Optional[List[_OMG_O19_CONTAINER_OBSERVATION]] = Field(
        default=None,
        title="CONTAINER_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
