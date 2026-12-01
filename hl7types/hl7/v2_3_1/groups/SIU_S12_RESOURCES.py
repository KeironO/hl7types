"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SIU_S12.RESOURCES
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RGS import RGS

from .SIU_S12_GENERAL_RESOURCE import SIU_S12_GENERAL_RESOURCE
from .SIU_S12_LOCATION_RESOURCE import SIU_S12_LOCATION_RESOURCE
from .SIU_S12_PERSONNEL_RESOURCE import SIU_S12_PERSONNEL_RESOURCE
from .SIU_S12_SERVICE import SIU_S12_SERVICE

_RGS = RGS
_SIU_S12_GENERAL_RESOURCE = SIU_S12_GENERAL_RESOURCE
_SIU_S12_LOCATION_RESOURCE = SIU_S12_LOCATION_RESOURCE
_SIU_S12_PERSONNEL_RESOURCE = SIU_S12_PERSONNEL_RESOURCE
_SIU_S12_SERVICE = SIU_S12_SERVICE


class SIU_S12_RESOURCES(HL7Group):
    """HL7 v2 SIU_S12.RESOURCES group.

    Attributes:
        RGS (RGS): RGS - resource group segment, required
        SERVICE (Optional[List[SIU_S12_SERVICE]]): optional
        GENERAL_RESOURCE (Optional[List[SIU_S12_GENERAL_RESOURCE]]): optional
        LOCATION_RESOURCE (Optional[List[SIU_S12_LOCATION_RESOURCE]]): optional
        PERSONNEL_RESOURCE (Optional[List[SIU_S12_PERSONNEL_RESOURCE]]): optional
    """

    group_name = 'SIU_S12.RESOURCES'
    version = '2.3.1'
    declared_members = (
        Member('RGS', _RGS, 1, 1, 1, 'segment'),
        Member('SERVICE', _SIU_S12_SERVICE, 2, 0, None, 'group'),
        Member('GENERAL_RESOURCE', _SIU_S12_GENERAL_RESOURCE, 3, 0, None, 'group'),
        Member('LOCATION_RESOURCE', _SIU_S12_LOCATION_RESOURCE, 4, 0, None, 'group'),
        Member('PERSONNEL_RESOURCE', _SIU_S12_PERSONNEL_RESOURCE, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RGS', _RGS, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SERVICE', _SIU_S12_SERVICE, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('GENERAL_RESOURCE', _SIU_S12_GENERAL_RESOURCE, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('LOCATION_RESOURCE', _SIU_S12_LOCATION_RESOURCE, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PERSONNEL_RESOURCE', _SIU_S12_PERSONNEL_RESOURCE, 5, 0, None, 'group')),
        )),
    )

    RGS: _RGS = Field(
        title="RGS",
        description="RGS - resource group segment",
    )

    SERVICE: Optional[List[_SIU_S12_SERVICE]] = Field(
        default=None,
        title="SERVICE",
    )

    GENERAL_RESOURCE: Optional[List[_SIU_S12_GENERAL_RESOURCE]] = Field(
        default=None,
        title="GENERAL_RESOURCE",
    )

    LOCATION_RESOURCE: Optional[List[_SIU_S12_LOCATION_RESOURCE]] = Field(
        default=None,
        title="LOCATION_RESOURCE",
    )

    PERSONNEL_RESOURCE: Optional[List[_SIU_S12_PERSONNEL_RESOURCE]] = Field(
        default=None,
        title="PERSONNEL_RESOURCE",
    )

    model_config = ConfigDict(populate_by_name=True)
