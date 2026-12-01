"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCI_I22.RESOURCES
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RGS import RGS

from .CCI_I22_RESOURCE_DETAIL import CCI_I22_RESOURCE_DETAIL

_CCI_I22_RESOURCE_DETAIL = CCI_I22_RESOURCE_DETAIL
_RGS = RGS


class CCI_I22_RESOURCES(HL7Group):
    """HL7 v2 CCI_I22.RESOURCES group.

    Attributes:
        RGS (RGS): Resource Group, required
        RESOURCE_DETAIL (Optional[List[CCI_I22_RESOURCE_DETAIL]]): optional
    """

    group_name = 'CCI_I22.RESOURCES'
    version = '2.8.1'
    declared_members = (
        Member('RGS', _RGS, 1, 1, 1, 'segment'),
        Member('RESOURCE_DETAIL', _CCI_I22_RESOURCE_DETAIL, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RGS', _RGS, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('RESOURCE_DETAIL', _CCI_I22_RESOURCE_DETAIL, 2, 0, None, 'group')),
        )),
    )

    RGS: _RGS = Field(
        title="RGS",
        description="Resource Group",
    )

    RESOURCE_DETAIL: Optional[List[_CCI_I22_RESOURCE_DETAIL]] = Field(
        default=None,
        title="RESOURCE_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
