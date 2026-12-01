"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CQU_I19.PROBLEM
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRB import PRB
from ..segments.VAR import VAR

from .CQU_I19_PROBLEM_OBSERVATION import CQU_I19_PROBLEM_OBSERVATION
from .CQU_I19_ROLE_PROBLEM import CQU_I19_ROLE_PROBLEM

_CQU_I19_PROBLEM_OBSERVATION = CQU_I19_PROBLEM_OBSERVATION
_CQU_I19_ROLE_PROBLEM = CQU_I19_ROLE_PROBLEM
_PRB = PRB
_VAR = VAR


class CQU_I19_PROBLEM(HL7Group):
    """HL7 v2 CQU_I19.PROBLEM group.

    Attributes:
        PRB (PRB): Problem Details, required
        VAR (Optional[List[VAR]]): Variance, optional
        ROLE_PROBLEM (Optional[List[CQU_I19_ROLE_PROBLEM]]): optional
        PROBLEM_OBSERVATION (Optional[List[CQU_I19_PROBLEM_OBSERVATION]]): optional
    """

    group_name = 'CQU_I19.PROBLEM'
    version = '2.8.1'
    declared_members = (
        Member('PRB', _PRB, 1, 1, 1, 'segment'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
        Member('ROLE_PROBLEM', _CQU_I19_ROLE_PROBLEM, 3, 0, None, 'group'),
        Member('PROBLEM_OBSERVATION', _CQU_I19_PROBLEM_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PRB', _PRB, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROLE_PROBLEM', _CQU_I19_ROLE_PROBLEM, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('PROBLEM_OBSERVATION', _CQU_I19_PROBLEM_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    PRB: _PRB = Field(
        title="PRB",
        description="Problem Details",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    ROLE_PROBLEM: Optional[List[_CQU_I19_ROLE_PROBLEM]] = Field(
        default=None,
        title="ROLE_PROBLEM",
    )

    PROBLEM_OBSERVATION: Optional[List[_CQU_I19_PROBLEM_OBSERVATION]] = Field(
        default=None,
        title="PROBLEM_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
