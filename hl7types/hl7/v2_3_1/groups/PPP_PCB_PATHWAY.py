"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PPP_PCB.PATHWAY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PTH import PTH
from ..segments.VAR import VAR

from .PPP_PCB_PATHWAY_ROLE import PPP_PCB_PATHWAY_ROLE
from .PPP_PCB_PROBLEM import PPP_PCB_PROBLEM

_NTE = NTE
_PPP_PCB_PATHWAY_ROLE = PPP_PCB_PATHWAY_ROLE
_PPP_PCB_PROBLEM = PPP_PCB_PROBLEM
_PTH = PTH
_VAR = VAR


class PPP_PCB_PATHWAY(HL7Group):
    """HL7 v2 PPP_PCB.PATHWAY group.

    Attributes:
        PTH (PTH): Pathway, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        VAR (Optional[List[VAR]]): Variance, optional
        PATHWAY_ROLE (Optional[List[PPP_PCB_PATHWAY_ROLE]]): optional
        PROBLEM (Optional[List[PPP_PCB_PROBLEM]]): optional
    """

    group_name = 'PPP_PCB.PATHWAY'
    version = '2.3.1'
    declared_members = (
        Member('PTH', _PTH, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('VAR', _VAR, 3, 0, None, 'segment'),
        Member('PATHWAY_ROLE', _PPP_PCB_PATHWAY_ROLE, 4, 0, None, 'group'),
        Member('PROBLEM', _PPP_PCB_PROBLEM, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PTH', _PTH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('VAR', _VAR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PATHWAY_ROLE', _PPP_PCB_PATHWAY_ROLE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PROBLEM', _PPP_PCB_PROBLEM, 5, 0, None, 'group')),
        )),
    )

    PTH: _PTH = Field(
        title="PTH",
        description="Pathway",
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

    PATHWAY_ROLE: Optional[List[_PPP_PCB_PATHWAY_ROLE]] = Field(
        default=None,
        title="PATHWAY_ROLE",
    )

    PROBLEM: Optional[List[_PPP_PCB_PROBLEM]] = Field(
        default=None,
        title="PROBLEM",
    )

    model_config = ConfigDict(populate_by_name=True)
