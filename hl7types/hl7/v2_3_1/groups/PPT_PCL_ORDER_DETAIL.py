"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PPT_PCL.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.VAR import VAR

from .PPT_PCL_CHOICE import PPT_PCL_CHOICE
from .PPT_PCL_ORDER_OBSERVATION import PPT_PCL_ORDER_OBSERVATION

_NTE = NTE
_PPT_PCL_CHOICE = PPT_PCL_CHOICE
_PPT_PCL_ORDER_OBSERVATION = PPT_PCL_ORDER_OBSERVATION
_VAR = VAR


class PPT_PCL_ORDER_DETAIL(HL7Group):
    """HL7 v2 PPT_PCL.ORDER_DETAIL group.

    Attributes:
        CHOICE (PPT_PCL_CHOICE): required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        ORDER_OBSERVATION (Optional[List[PPT_PCL_ORDER_OBSERVATION]]): optional
    """

    group_name = 'PPT_PCL.ORDER_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('CHOICE', _PPT_PCL_CHOICE, 1, 1, 1, 'group'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('ORDER_OBSERVATION', _PPT_PCL_ORDER_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CHOICE', _PPT_PCL_CHOICE, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ORDER_OBSERVATION', _PPT_PCL_ORDER_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    CHOICE: _PPT_PCL_CHOICE = Field(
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

    ORDER_OBSERVATION: Optional[List[_PPT_PCL_ORDER_OBSERVATION]] = Field(
        default=None,
        title="ORDER_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
