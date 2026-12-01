"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCI_I22.RESOURCE_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .CCI_I22_RESOURCE_OBJECT import CCI_I22_RESOURCE_OBJECT
from .CCI_I22_RESOURCE_OBSERVATION import CCI_I22_RESOURCE_OBSERVATION

_CCI_I22_RESOURCE_OBJECT = CCI_I22_RESOURCE_OBJECT
_CCI_I22_RESOURCE_OBSERVATION = CCI_I22_RESOURCE_OBSERVATION


class CCI_I22_RESOURCE_DETAIL(HL7Group):
    """HL7 v2 CCI_I22.RESOURCE_DETAIL group.

    Attributes:
        RESOURCE_OBJECT (CCI_I22_RESOURCE_OBJECT): required
        RESOURCE_OBSERVATION (Optional[List[CCI_I22_RESOURCE_OBSERVATION]]): optional
    """

    group_name = 'CCI_I22.RESOURCE_DETAIL'
    version = '2.8.1'
    declared_members = (
        Member('RESOURCE_OBJECT', _CCI_I22_RESOURCE_OBJECT, 1, 1, 1, 'group'),
        Member('RESOURCE_OBSERVATION', _CCI_I22_RESOURCE_OBSERVATION, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RESOURCE_OBJECT', _CCI_I22_RESOURCE_OBJECT, 1, 1, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('RESOURCE_OBSERVATION', _CCI_I22_RESOURCE_OBSERVATION, 2, 0, None, 'group')),
        )),
    )

    RESOURCE_OBJECT: _CCI_I22_RESOURCE_OBJECT = Field(
        title="RESOURCE_OBJECT",
    )

    RESOURCE_OBSERVATION: Optional[List[_CCI_I22_RESOURCE_OBSERVATION]] = Field(
        default=None,
        title="RESOURCE_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
