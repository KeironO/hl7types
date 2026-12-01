"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PPG_PCG.GOAL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.GOL import GOL
from ..segments.NTE import NTE
from ..segments.VAR import VAR

from .PPG_PCG_GOAL_OBSERVATION import PPG_PCG_GOAL_OBSERVATION
from .PPG_PCG_GOAL_ROLE import PPG_PCG_GOAL_ROLE
from .PPG_PCG_ORDER import PPG_PCG_ORDER
from .PPG_PCG_PROBLEM import PPG_PCG_PROBLEM

_GOL = GOL
_NTE = NTE
_PPG_PCG_GOAL_OBSERVATION = PPG_PCG_GOAL_OBSERVATION
_PPG_PCG_GOAL_ROLE = PPG_PCG_GOAL_ROLE
_PPG_PCG_ORDER = PPG_PCG_ORDER
_PPG_PCG_PROBLEM = PPG_PCG_PROBLEM
_VAR = VAR


class PPG_PCG_GOAL(HL7Group):
    """HL7 v2 PPG_PCG.GOAL group.

    Attributes:
        GOL (GOL): Goal Detail, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        GOAL_ROLE (Optional[List[PPG_PCG_GOAL_ROLE]]): optional
        GOAL_OBSERVATION (Optional[List[PPG_PCG_GOAL_OBSERVATION]]): optional
        PROBLEM (Optional[List[PPG_PCG_PROBLEM]]): optional
        ORDER (Optional[List[PPG_PCG_ORDER]]): optional
    """

    group_name = 'PPG_PCG.GOAL'
    version = '2.3.1'
    declared_members = (
        Member('GOL', _GOL, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('GOAL_ROLE', _PPG_PCG_GOAL_ROLE, 4, 0, None, 'group'),
        Member('GOAL_OBSERVATION', _PPG_PCG_GOAL_OBSERVATION, 5, 0, None, 'group'),
        Member('PROBLEM', _PPG_PCG_PROBLEM, 6, 0, None, 'group'),
        Member('ORDER', _PPG_PCG_ORDER, 7, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('GOL', _GOL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('GOAL_ROLE', _PPG_PCG_GOAL_ROLE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('GOAL_OBSERVATION', _PPG_PCG_GOAL_OBSERVATION, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('PROBLEM', _PPG_PCG_PROBLEM, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('ORDER', _PPG_PCG_ORDER, 7, 0, None, 'group')),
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

    GOAL_ROLE: Optional[List[_PPG_PCG_GOAL_ROLE]] = Field(
        default=None,
        title="GOAL_ROLE",
    )

    GOAL_OBSERVATION: Optional[List[_PPG_PCG_GOAL_OBSERVATION]] = Field(
        default=None,
        title="GOAL_OBSERVATION",
    )

    PROBLEM: Optional[List[_PPG_PCG_PROBLEM]] = Field(
        default=None,
        title="PROBLEM",
    )

    ORDER: Optional[List[_PPG_PCG_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
