"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CQU_I19.RESOURCES
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RGS import RGS

from .CQU_I19_RESOURCE_DETAIL import CQU_I19_RESOURCE_DETAIL

_CQU_I19_RESOURCE_DETAIL = CQU_I19_RESOURCE_DETAIL
_RGS = RGS


class CQU_I19_RESOURCES(HL7Group):
    """HL7 v2 CQU_I19.RESOURCES group.

    Attributes:
        RGS (RGS): Resource Group, required
        RESOURCE_DETAIL (Optional[List[CQU_I19_RESOURCE_DETAIL]]): optional
    """

    group_name = 'CQU_I19.RESOURCES'
    version = '2.8.2'
    declared_members = (
        Member('RGS', _RGS, 1, 1, 1, 'segment'),
        Member('RESOURCE_DETAIL', _CQU_I19_RESOURCE_DETAIL, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RGS', _RGS, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('RESOURCE_DETAIL', _CQU_I19_RESOURCE_DETAIL, 2, 0, None, 'group')),
        )),
    )

    RGS: _RGS = Field(
        title="RGS",
        description="Resource Group",
    )

    RESOURCE_DETAIL: Optional[List[_CQU_I19_RESOURCE_DETAIL]] = Field(
        default=None,
        title="RESOURCE_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
