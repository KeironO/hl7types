"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PTR_PCF.GOAL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.GOL import GOL
from ..segments.NTE import NTE
from ..segments.VAR import VAR

from .PTR_PCF_GOAL_OBSERVATION import PTR_PCF_GOAL_OBSERVATION
from .PTR_PCF_GOAL_ROLE import PTR_PCF_GOAL_ROLE

_GOL = GOL
_NTE = NTE
_PTR_PCF_GOAL_OBSERVATION = PTR_PCF_GOAL_OBSERVATION
_PTR_PCF_GOAL_ROLE = PTR_PCF_GOAL_ROLE
_VAR = VAR


class PTR_PCF_GOAL(HL7Group):
    """HL7 v2 PTR_PCF.GOAL group.

    Attributes:
        GOL (GOL): Goal Detail, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        GOAL_ROLE (Optional[List[PTR_PCF_GOAL_ROLE]]): optional
        GOAL_OBSERVATION (Optional[List[PTR_PCF_GOAL_OBSERVATION]]): optional
    """

    group_name = 'PTR_PCF.GOAL'
    version = '2.3.1'
    declared_members = (
        Member('GOL', _GOL, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('GOAL_ROLE', _PTR_PCF_GOAL_ROLE, 4, 0, None, 'group'),
        Member('GOAL_OBSERVATION', _PTR_PCF_GOAL_OBSERVATION, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('GOL', _GOL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('GOAL_ROLE', _PTR_PCF_GOAL_ROLE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('GOAL_OBSERVATION', _PTR_PCF_GOAL_OBSERVATION, 5, 0, None, 'group')),
        )),
    )

    GOL: _GOL = Field(
        title="GOL",
        description="Goal Detail",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    GOAL_ROLE: Optional[List[_PTR_PCF_GOAL_ROLE]] = Field(
        default=None,
        title="GOAL_ROLE",
    )

    GOAL_OBSERVATION: Optional[List[_PTR_PCF_GOAL_OBSERVATION]] = Field(
        default=None,
        title="GOAL_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
