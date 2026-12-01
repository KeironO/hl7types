"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CCU_I20.GOAL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.GOL import GOL
from ..segments.VAR import VAR

from .CCU_I20_GOAL_OBSERVATION import CCU_I20_GOAL_OBSERVATION
from .CCU_I20_ROLE_GOAL import CCU_I20_ROLE_GOAL

_CCU_I20_GOAL_OBSERVATION = CCU_I20_GOAL_OBSERVATION
_CCU_I20_ROLE_GOAL = CCU_I20_ROLE_GOAL
_GOL = GOL
_VAR = VAR


class CCU_I20_GOAL(HL7Group):
    """HL7 v2 CCU_I20.GOAL group.

    Attributes:
        GOL (GOL): Goal Detail, required
        VAR (Optional[List[VAR]]): Variance, optional
        ROLE_GOAL (Optional[List[CCU_I20_ROLE_GOAL]]): optional
        GOAL_OBSERVATION (Optional[List[CCU_I20_GOAL_OBSERVATION]]): optional
    """

    group_name = 'CCU_I20.GOAL'
    version = '2.8.2'
    declared_members = (
        Member('GOL', _GOL, 1, 1, 1, 'segment'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
        Member('ROLE_GOAL', _CCU_I20_ROLE_GOAL, 3, 0, None, 'group'),
        Member('GOAL_OBSERVATION', _CCU_I20_GOAL_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('GOL', _GOL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROLE_GOAL', _CCU_I20_ROLE_GOAL, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('GOAL_OBSERVATION', _CCU_I20_GOAL_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    GOL: _GOL = Field(
        title="GOL",
        description="Goal Detail",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    ROLE_GOAL: Optional[List[_CCU_I20_ROLE_GOAL]] = Field(
        default=None,
        title="ROLE_GOAL",
    )

    GOAL_OBSERVATION: Optional[List[_CCU_I20_GOAL_OBSERVATION]] = Field(
        default=None,
        title="GOAL_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
