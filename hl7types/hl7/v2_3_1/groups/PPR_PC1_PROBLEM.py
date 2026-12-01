"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PPR_PC1.PROBLEM
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PRB import PRB
from ..segments.VAR import VAR

from .PPR_PC1_GOAL import PPR_PC1_GOAL
from .PPR_PC1_ORDER import PPR_PC1_ORDER
from .PPR_PC1_PATHWAY import PPR_PC1_PATHWAY
from .PPR_PC1_PATHWAY_OBSERVATION import PPR_PC1_PATHWAY_OBSERVATION
from .PPR_PC1_PROBLEM_ROLE import PPR_PC1_PROBLEM_ROLE

_NTE = NTE
_PPR_PC1_GOAL = PPR_PC1_GOAL
_PPR_PC1_ORDER = PPR_PC1_ORDER
_PPR_PC1_PATHWAY = PPR_PC1_PATHWAY
_PPR_PC1_PATHWAY_OBSERVATION = PPR_PC1_PATHWAY_OBSERVATION
_PPR_PC1_PROBLEM_ROLE = PPR_PC1_PROBLEM_ROLE
_PRB = PRB
_VAR = VAR


class PPR_PC1_PROBLEM(HL7Group):
    """HL7 v2 PPR_PC1.PROBLEM group.

    Attributes:
        PRB (PRB): Problem Detail, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        PROBLEM_ROLE (Optional[List[PPR_PC1_PROBLEM_ROLE]]): optional
        PATHWAY (Optional[List[PPR_PC1_PATHWAY]]): optional
        PATHWAY_OBSERVATION (Optional[List[PPR_PC1_PATHWAY_OBSERVATION]]): optional
        GOAL (Optional[List[PPR_PC1_GOAL]]): optional
        ORDER (Optional[List[PPR_PC1_ORDER]]): optional
    """

    group_name = 'PPR_PC1.PROBLEM'
    version = '2.3.1'
    declared_members = (
        Member('PRB', _PRB, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('PROBLEM_ROLE', _PPR_PC1_PROBLEM_ROLE, 4, 0, None, 'group'),
        Member('PATHWAY', _PPR_PC1_PATHWAY, 5, 0, None, 'group'),
        Member('PATHWAY_OBSERVATION', _PPR_PC1_PATHWAY_OBSERVATION, 6, 0, None, 'group'),
        Member('GOAL', _PPR_PC1_GOAL, 7, 0, None, 'group'),
        Member('ORDER', _PPR_PC1_ORDER, 8, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PRB', _PRB, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PROBLEM_ROLE', _PPR_PC1_PROBLEM_ROLE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PATHWAY', _PPR_PC1_PATHWAY, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('PATHWAY_OBSERVATION', _PPR_PC1_PATHWAY_OBSERVATION, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('GOAL', _PPR_PC1_GOAL, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('ORDER', _PPR_PC1_ORDER, 8, 0, None, 'group')),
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

    PROBLEM_ROLE: Optional[List[_PPR_PC1_PROBLEM_ROLE]] = Field(
        default=None,
        title="PROBLEM_ROLE",
    )

    PATHWAY: Optional[List[_PPR_PC1_PATHWAY]] = Field(
        default=None,
        title="PATHWAY",
    )

    PATHWAY_OBSERVATION: Optional[List[_PPR_PC1_PATHWAY_OBSERVATION]] = Field(
        default=None,
        title="PATHWAY_OBSERVATION",
    )

    GOAL: Optional[List[_PPR_PC1_GOAL]] = Field(
        default=None,
        title="GOAL",
    )

    ORDER: Optional[List[_PPR_PC1_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
