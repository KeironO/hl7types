"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OML_O39.SPECIMEN_CONTAINER_IN_PACKAGE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SAC import SAC

from .OML_O39_CONTAINER_OBSERVATION import OML_O39_CONTAINER_OBSERVATION

_OML_O39_CONTAINER_OBSERVATION = OML_O39_CONTAINER_OBSERVATION
_SAC = SAC


class OML_O39_SPECIMEN_CONTAINER_IN_PACKAGE(HL7Group):
    """HL7 v2 OML_O39.SPECIMEN_CONTAINER_IN_PACKAGE group.

    Attributes:
        SAC (SAC): Specimen Container detail, required
        CONTAINER_OBSERVATION (Optional[List[OML_O39_CONTAINER_OBSERVATION]]): optional
    """

    group_name = 'OML_O39.SPECIMEN_CONTAINER_IN_PACKAGE'
    version = '2.8.1'
    declared_members = (
        Member('SAC', _SAC, 1, 1, 1, 'segment'),
        Member('CONTAINER_OBSERVATION', _OML_O39_CONTAINER_OBSERVATION, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SAC', _SAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('CONTAINER_OBSERVATION', _OML_O39_CONTAINER_OBSERVATION, 2, 0, None, 'group')),
        )),
    )

    SAC: _SAC = Field(
        title="SAC",
        description="Specimen Container detail",
    )

    CONTAINER_OBSERVATION: Optional[List[_OML_O39_CONTAINER_OBSERVATION]] = Field(
        default=None,
        title="CONTAINER_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
