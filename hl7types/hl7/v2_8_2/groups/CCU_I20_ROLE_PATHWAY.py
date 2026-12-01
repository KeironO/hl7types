"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CCU_I20.ROLE_PATHWAY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.VAR import VAR

from .CCU_I20_ROLE_PATHWAY_OBJECT import CCU_I20_ROLE_PATHWAY_OBJECT

_CCU_I20_ROLE_PATHWAY_OBJECT = CCU_I20_ROLE_PATHWAY_OBJECT
_VAR = VAR


class CCU_I20_ROLE_PATHWAY(HL7Group):
    """HL7 v2 CCU_I20.ROLE_PATHWAY group.

    Attributes:
        ROLE_PATHWAY_OBJECT (CCU_I20_ROLE_PATHWAY_OBJECT): required
        VAR (Optional[List[VAR]]): Variance, optional
    """

    group_name = 'CCU_I20.ROLE_PATHWAY'
    version = '2.8.2'
    declared_members = (
        Member('ROLE_PATHWAY_OBJECT', _CCU_I20_ROLE_PATHWAY_OBJECT, 1, 1, 1, 'group'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ROLE_PATHWAY_OBJECT', _CCU_I20_ROLE_PATHWAY_OBJECT, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
        )),
    )

    ROLE_PATHWAY_OBJECT: _CCU_I20_ROLE_PATHWAY_OBJECT = Field(
        title="ROLE_PATHWAY_OBJECT",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    model_config = ConfigDict(populate_by_name=True)
