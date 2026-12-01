"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PRR_PC5.PROBLEM
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PRB import PRB
from ..segments.VAR import VAR

from .PRR_PC5_GOAL import PRR_PC5_GOAL
from .PRR_PC5_ORDER import PRR_PC5_ORDER
from .PRR_PC5_PROBLEM_OBSERVATION import PRR_PC5_PROBLEM_OBSERVATION
from .PRR_PC5_PROBLEM_PATHWAY import PRR_PC5_PROBLEM_PATHWAY
from .PRR_PC5_PROBLEM_ROLE import PRR_PC5_PROBLEM_ROLE

_NTE = NTE
_PRB = PRB
_PRR_PC5_GOAL = PRR_PC5_GOAL
_PRR_PC5_ORDER = PRR_PC5_ORDER
_PRR_PC5_PROBLEM_OBSERVATION = PRR_PC5_PROBLEM_OBSERVATION
_PRR_PC5_PROBLEM_PATHWAY = PRR_PC5_PROBLEM_PATHWAY
_PRR_PC5_PROBLEM_ROLE = PRR_PC5_PROBLEM_ROLE
_VAR = VAR


class PRR_PC5_PROBLEM(HL7Group):
    """HL7 v2 PRR_PC5.PROBLEM group.

    Attributes:
        PRB (PRB): Problem Detail, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        PROBLEM_ROLE (Optional[List[PRR_PC5_PROBLEM_ROLE]]): optional
        PROBLEM_PATHWAY (Optional[List[PRR_PC5_PROBLEM_PATHWAY]]): optional
        PROBLEM_OBSERVATION (Optional[List[PRR_PC5_PROBLEM_OBSERVATION]]): optional
        GOAL (Optional[List[PRR_PC5_GOAL]]): optional
        ORDER (Optional[List[PRR_PC5_ORDER]]): optional
    """

    group_name = 'PRR_PC5.PROBLEM'
    version = '2.3.1'
    declared_members = (
        Member('PRB', _PRB, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('PROBLEM_ROLE', _PRR_PC5_PROBLEM_ROLE, 4, 0, None, 'group'),
        Member('PROBLEM_PATHWAY', _PRR_PC5_PROBLEM_PATHWAY, 5, 0, None, 'group'),
        Member('PROBLEM_OBSERVATION', _PRR_PC5_PROBLEM_OBSERVATION, 6, 0, None, 'group'),
        Member('GOAL', _PRR_PC5_GOAL, 7, 0, None, 'group'),
        Member('ORDER', _PRR_PC5_ORDER, 8, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PRB', _PRB, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PROBLEM_ROLE', _PRR_PC5_PROBLEM_ROLE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PROBLEM_PATHWAY', _PRR_PC5_PROBLEM_PATHWAY, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('PROBLEM_OBSERVATION', _PRR_PC5_PROBLEM_OBSERVATION, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('GOAL', _PRR_PC5_GOAL, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('ORDER', _PRR_PC5_ORDER, 8, 0, None, 'group')),
        )),
    )

    PRB: _PRB = Field(
        title="PRB",
        description="Problem Detail",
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

    PROBLEM_ROLE: Optional[List[_PRR_PC5_PROBLEM_ROLE]] = Field(
        default=None,
        title="PROBLEM_ROLE",
    )

    PROBLEM_PATHWAY: Optional[List[_PRR_PC5_PROBLEM_PATHWAY]] = Field(
        default=None,
        title="PROBLEM_PATHWAY",
    )

    PROBLEM_OBSERVATION: Optional[List[_PRR_PC5_PROBLEM_OBSERVATION]] = Field(
        default=None,
        title="PROBLEM_OBSERVATION",
    )

    GOAL: Optional[List[_PRR_PC5_GOAL]] = Field(
        default=None,
        title="GOAL",
    )

    ORDER: Optional[List[_PRR_PC5_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
