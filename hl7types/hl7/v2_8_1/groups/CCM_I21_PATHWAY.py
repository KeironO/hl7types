"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCM_I21.PATHWAY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PTH import PTH
from ..segments.VAR import VAR

from .CCM_I21_PATHWAY_OBSERVATION import CCM_I21_PATHWAY_OBSERVATION
from .CCM_I21_ROLE_PATHWAY import CCM_I21_ROLE_PATHWAY

_CCM_I21_PATHWAY_OBSERVATION = CCM_I21_PATHWAY_OBSERVATION
_CCM_I21_ROLE_PATHWAY = CCM_I21_ROLE_PATHWAY
_PTH = PTH
_VAR = VAR


class CCM_I21_PATHWAY(HL7Group):
    """HL7 v2 CCM_I21.PATHWAY group.

    Attributes:
        PTH (PTH): Pathway, required
        VAR (Optional[List[VAR]]): Variance, optional
        ROLE_PATHWAY (Optional[List[CCM_I21_ROLE_PATHWAY]]): optional
        PATHWAY_OBSERVATION (Optional[List[CCM_I21_PATHWAY_OBSERVATION]]): optional
    """

    group_name = 'CCM_I21.PATHWAY'
    version = '2.8.1'
    declared_members = (
        Member('PTH', _PTH, 1, 1, 1, 'segment'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
        Member('ROLE_PATHWAY', _CCM_I21_ROLE_PATHWAY, 3, 0, None, 'group'),
        Member('PATHWAY_OBSERVATION', _CCM_I21_PATHWAY_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PTH', _PTH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROLE_PATHWAY', _CCM_I21_ROLE_PATHWAY, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('PATHWAY_OBSERVATION', _CCM_I21_PATHWAY_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    PTH: _PTH = Field(
        title="PTH",
        description="Pathway",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    ROLE_PATHWAY: Optional[List[_CCM_I21_ROLE_PATHWAY]] = Field(
        default=None,
        title="ROLE_PATHWAY",
    )

    PATHWAY_OBSERVATION: Optional[List[_CCM_I21_PATHWAY_OBSERVATION]] = Field(
        default=None,
        title="PATHWAY_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
