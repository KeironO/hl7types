"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCI_I22.GOAL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.GOL import GOL
from ..segments.VAR import VAR

from .CCI_I22_GOAL_OBSERVATION import CCI_I22_GOAL_OBSERVATION
from .CCI_I22_ROLE_GOAL import CCI_I22_ROLE_GOAL

_CCI_I22_GOAL_OBSERVATION = CCI_I22_GOAL_OBSERVATION
_CCI_I22_ROLE_GOAL = CCI_I22_ROLE_GOAL
_GOL = GOL
_VAR = VAR


class CCI_I22_GOAL(HL7Group):
    """HL7 v2 CCI_I22.GOAL group.

    Attributes:
        GOL (GOL): Goal Detail, required
        VAR (Optional[List[VAR]]): Variance, optional
        ROLE_GOAL (Optional[List[CCI_I22_ROLE_GOAL]]): optional
        GOAL_OBSERVATION (Optional[List[CCI_I22_GOAL_OBSERVATION]]): optional
    """

    group_name = 'CCI_I22.GOAL'
    version = '2.8.1'
    declared_members = (
        Member('GOL', _GOL, 1, 1, 1, 'segment'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
        Member('ROLE_GOAL', _CCI_I22_ROLE_GOAL, 3, 0, None, 'group'),
        Member('GOAL_OBSERVATION', _CCI_I22_GOAL_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('GOL', _GOL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROLE_GOAL', _CCI_I22_ROLE_GOAL, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('GOAL_OBSERVATION', _CCI_I22_GOAL_OBSERVATION, 4, 0, None, 'group')),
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

    ROLE_GOAL: Optional[List[_CCI_I22_ROLE_GOAL]] = Field(
        default=None,
        title="ROLE_GOAL",
    )

    GOAL_OBSERVATION: Optional[List[_CCI_I22_GOAL_OBSERVATION]] = Field(
        default=None,
        title="GOAL_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
