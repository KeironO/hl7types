"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PPG_PCG.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.VAR import VAR

from .PPG_PCG_CHOICE import PPG_PCG_CHOICE
from .PPG_PCG_ORDER_OBSERVATION import PPG_PCG_ORDER_OBSERVATION

_NTE = NTE
_PPG_PCG_CHOICE = PPG_PCG_CHOICE
_PPG_PCG_ORDER_OBSERVATION = PPG_PCG_ORDER_OBSERVATION
_VAR = VAR


class PPG_PCG_ORDER_DETAIL(HL7Group):
    """HL7 v2 PPG_PCG.ORDER_DETAIL group.

    Attributes:
        CHOICE (PPG_PCG_CHOICE): required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        ORDER_OBSERVATION (Optional[List[PPG_PCG_ORDER_OBSERVATION]]): optional
    """

    group_name = 'PPG_PCG.ORDER_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('CHOICE', _PPG_PCG_CHOICE, 1, 1, 1, 'group'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('ORDER_OBSERVATION', _PPG_PCG_ORDER_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CHOICE', _PPG_PCG_CHOICE, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ORDER_OBSERVATION', _PPG_PCG_ORDER_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    CHOICE: _PPG_PCG_CHOICE = Field(
        title="CHOICE",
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

    ORDER_OBSERVATION: Optional[List[_PPG_PCG_ORDER_OBSERVATION]] = Field(
        default=None,
        title="ORDER_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
