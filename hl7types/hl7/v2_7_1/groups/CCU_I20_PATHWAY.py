"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCU_I20.PATHWAY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBX import OBX
from ..segments.PTH import PTH
from ..segments.VAR import VAR

from .CCU_I20_ROLE_PATHWAY import CCU_I20_ROLE_PATHWAY

_CCU_I20_ROLE_PATHWAY = CCU_I20_ROLE_PATHWAY
_OBX = OBX
_PTH = PTH
_VAR = VAR


class CCU_I20_PATHWAY(HL7Group):
    """HL7 v2 CCU_I20.PATHWAY group.

    Attributes:
        PTH (PTH): Pathway, required
        VAR (Optional[List[VAR]]): Variance, optional
        ROLE_PATHWAY (Optional[List[CCU_I20_ROLE_PATHWAY]]): optional
        OBX (Optional[List[OBX]]): Observation/Result, optional
    """

    group_name = 'CCU_I20.PATHWAY'
    version = '2.7.1'
    declared_members = (
        Member('PTH', _PTH, 1, 1, 1, 'segment'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
        Member('ROLE_PATHWAY', _CCU_I20_ROLE_PATHWAY, 3, 0, None, 'group'),
        Member('OBX', _OBX, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PTH', _PTH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ROLE_PATHWAY', _CCU_I20_ROLE_PATHWAY, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('OBX', _OBX, 4, 0, None, 'segment')),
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

    ROLE_PATHWAY: Optional[List[_CCU_I20_ROLE_PATHWAY]] = Field(
        default=None,
        title="ROLE_PATHWAY",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
