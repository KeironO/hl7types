"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PGL_PC6.GOAL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.GOL import GOL
from ..segments.NTE import NTE
from ..segments.VAR import VAR

from .PGL_PC6_GOAL_ROLE import PGL_PC6_GOAL_ROLE
from .PGL_PC6_OBSERVATION import PGL_PC6_OBSERVATION
from .PGL_PC6_ORDER import PGL_PC6_ORDER
from .PGL_PC6_PATHWAY import PGL_PC6_PATHWAY
from .PGL_PC6_PROBLEM import PGL_PC6_PROBLEM

_GOL = GOL
_NTE = NTE
_PGL_PC6_GOAL_ROLE = PGL_PC6_GOAL_ROLE
_PGL_PC6_OBSERVATION = PGL_PC6_OBSERVATION
_PGL_PC6_ORDER = PGL_PC6_ORDER
_PGL_PC6_PATHWAY = PGL_PC6_PATHWAY
_PGL_PC6_PROBLEM = PGL_PC6_PROBLEM
_VAR = VAR


class PGL_PC6_GOAL(HL7Group):
    """HL7 v2 PGL_PC6.GOAL group.

    Attributes:
        GOL (GOL): Goal Detail, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        GOAL_ROLE (Optional[List[PGL_PC6_GOAL_ROLE]]): optional
        PATHWAY (Optional[List[PGL_PC6_PATHWAY]]): optional
        OBSERVATION (Optional[List[PGL_PC6_OBSERVATION]]): optional
        PROBLEM (Optional[List[PGL_PC6_PROBLEM]]): optional
        ORDER (Optional[List[PGL_PC6_ORDER]]): optional
    """

    group_name = 'PGL_PC6.GOAL'
    version = '2.3.1'
    declared_members = (
        Member('GOL', _GOL, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('GOAL_ROLE', _PGL_PC6_GOAL_ROLE, 4, 0, None, 'group'),
        Member('PATHWAY', _PGL_PC6_PATHWAY, 5, 0, None, 'group'),
        Member('OBSERVATION', _PGL_PC6_OBSERVATION, 6, 0, None, 'group'),
        Member('PROBLEM', _PGL_PC6_PROBLEM, 7, 0, None, 'group'),
        Member('ORDER', _PGL_PC6_ORDER, 8, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('GOL', _GOL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('GOAL_ROLE', _PGL_PC6_GOAL_ROLE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PATHWAY', _PGL_PC6_PATHWAY, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('OBSERVATION', _PGL_PC6_OBSERVATION, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('PROBLEM', _PGL_PC6_PROBLEM, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('ORDER', _PGL_PC6_ORDER, 8, 0, None, 'group')),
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

    GOAL_ROLE: Optional[List[_PGL_PC6_GOAL_ROLE]] = Field(
        default=None,
        title="GOAL_ROLE",
    )

    PATHWAY: Optional[List[_PGL_PC6_PATHWAY]] = Field(
        default=None,
        title="PATHWAY",
    )

    OBSERVATION: Optional[List[_PGL_PC6_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    PROBLEM: Optional[List[_PGL_PC6_PROBLEM]] = Field(
        default=None,
        title="PROBLEM",
    )

    ORDER: Optional[List[_PGL_PC6_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
