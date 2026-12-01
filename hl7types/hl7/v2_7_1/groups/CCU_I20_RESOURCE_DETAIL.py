"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCU_I20.RESOURCE_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBX import OBX

from .CCU_I20_RESOURCE_OBJECT import CCU_I20_RESOURCE_OBJECT

_CCU_I20_RESOURCE_OBJECT = CCU_I20_RESOURCE_OBJECT
_OBX = OBX


class CCU_I20_RESOURCE_DETAIL(HL7Group):
    """HL7 v2 CCU_I20.RESOURCE_DETAIL group.

    Attributes:
        RESOURCE_OBJECT (CCU_I20_RESOURCE_OBJECT): required
        OBX (Optional[List[OBX]]): Observation/Result, optional
    """

    group_name = 'CCU_I20.RESOURCE_DETAIL'
    version = '2.7.1'
    declared_members = (
        Member('RESOURCE_OBJECT', _CCU_I20_RESOURCE_OBJECT, 1, 1, 1, 'group'),
        Member('OBX', _OBX, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RESOURCE_OBJECT', _CCU_I20_RESOURCE_OBJECT, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('OBX', _OBX, 2, 0, None, 'segment')),
        )),
    )

    RESOURCE_OBJECT: _CCU_I20_RESOURCE_OBJECT = Field(
        title="RESOURCE_OBJECT",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
