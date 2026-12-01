"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: ORU_R01.ORDER_OBSERVATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC

from .ORU_R01_OBSERVATION import ORU_R01_OBSERVATION

_NTE = NTE
_OBR = OBR
_ORC = ORC
_ORU_R01_OBSERVATION = ORU_R01_OBSERVATION


class ORU_R01_ORDER_OBSERVATION(HL7Group):
    """HL7 v2 ORU_R01.ORDER_OBSERVATION group.

    Attributes:
        ORC (Optional[ORC]): COMMOM ORDER, optional
        OBR (OBR): OBSERVATION REQUEST, required
        NTE (Optional[List[NTE]]): NOTES AND COMMENTS, optional
        OBSERVATION (List[ORU_R01_OBSERVATION]): required
    """

    group_name = 'ORU_R01.ORDER_OBSERVATION'
    version = '2.2'
    declared_members = (
        Member('ORC', _ORC, 1, 0, 1, 'segment'),
        Member('OBR', _OBR, 2, 1, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('OBSERVATION', _ORU_R01_OBSERVATION, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('ORC', _ORC, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OBR', _OBR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('OBSERVATION', _ORU_R01_OBSERVATION, 4, 1, None, 'group')),
        )),
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="COMMOM ORDER",
    )

    OBR: _OBR = Field(
        title="OBR",
        description="OBSERVATION REQUEST",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NOTES AND COMMENTS",
    )

    OBSERVATION: List[_ORU_R01_OBSERVATION] = Field(
        min_length=1,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
