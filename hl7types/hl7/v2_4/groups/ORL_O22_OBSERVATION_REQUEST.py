"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ORL_O22.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.SAC import SAC

_OBR = OBR
_SAC = SAC


class ORL_O22_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 ORL_O22.OBSERVATION_REQUEST group.

    Attributes:
        OBR (OBR): Observation Request, required
        SAC (Optional[List[SAC]]): Specimen and container detail, optional
    """

    group_name = 'ORL_O22.OBSERVATION_REQUEST'
    version = '2.4'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('SAC', _SAC, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SAC', _SAC, 2, 0, None, 'segment')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    SAC: Optional[List[_SAC]] = Field(
        default=None,
        title="SAC",
        description="Specimen and container detail",
    )

    model_config = ConfigDict(populate_by_name=True)
