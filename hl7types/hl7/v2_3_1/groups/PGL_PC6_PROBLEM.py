"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PGL_PC6.PROBLEM
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PRB import PRB
from ..segments.VAR import VAR

from .PGL_PC6_PROBLEM_OBSERVATION import PGL_PC6_PROBLEM_OBSERVATION
from .PGL_PC6_PROBLEM_ROLE import PGL_PC6_PROBLEM_ROLE

_NTE = NTE
_PGL_PC6_PROBLEM_OBSERVATION = PGL_PC6_PROBLEM_OBSERVATION
_PGL_PC6_PROBLEM_ROLE = PGL_PC6_PROBLEM_ROLE
_PRB = PRB
_VAR = VAR


class PGL_PC6_PROBLEM(HL7Group):
    """HL7 v2 PGL_PC6.PROBLEM group.

    Attributes:
        PRB (PRB): Problem Detail, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        PROBLEM_ROLE (Optional[List[PGL_PC6_PROBLEM_ROLE]]): optional
        PROBLEM_OBSERVATION (Optional[List[PGL_PC6_PROBLEM_OBSERVATION]]): optional
    """

    group_name = 'PGL_PC6.PROBLEM'
    version = '2.3.1'
    declared_members = (
        Member('PRB', _PRB, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('PROBLEM_ROLE', _PGL_PC6_PROBLEM_ROLE, 4, 0, None, 'group'),
        Member('PROBLEM_OBSERVATION', _PGL_PC6_PROBLEM_OBSERVATION, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PRB', _PRB, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PROBLEM_ROLE', _PGL_PC6_PROBLEM_ROLE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PROBLEM_OBSERVATION', _PGL_PC6_PROBLEM_OBSERVATION, 5, 0, None, 'group')),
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

    PROBLEM_ROLE: Optional[List[_PGL_PC6_PROBLEM_ROLE]] = Field(
        default=None,
        title="PROBLEM_ROLE",
    )

    PROBLEM_OBSERVATION: Optional[List[_PGL_PC6_PROBLEM_OBSERVATION]] = Field(
        default=None,
        title="PROBLEM_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
