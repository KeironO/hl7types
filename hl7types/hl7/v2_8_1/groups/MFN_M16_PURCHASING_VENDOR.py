"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: MFN_M16.PURCHASING_VENDOR
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.VND import VND

from .MFN_M16_PACKAGING import MFN_M16_PACKAGING

_MFN_M16_PACKAGING = MFN_M16_PACKAGING
_VND = VND


class MFN_M16_PURCHASING_VENDOR(HL7Group):
    """HL7 v2 MFN_M16.PURCHASING_VENDOR group.

    Attributes:
        VND (VND): Purchasing Vendor, required
        PACKAGING (Optional[List[MFN_M16_PACKAGING]]): optional
    """

    group_name = 'MFN_M16.PURCHASING_VENDOR'
    version = '2.8.1'
    declared_members = (
        Member('VND', _VND, 1, 1, 1, 'segment'),
        Member('PACKAGING', _MFN_M16_PACKAGING, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('VND', _VND, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PACKAGING', _MFN_M16_PACKAGING, 2, 0, None, 'group')),
        )),
    )

    VND: _VND = Field(
        title="VND",
        description="Purchasing Vendor",
    )

    PACKAGING: Optional[List[_MFN_M16_PACKAGING]] = Field(
        default=None,
        title="PACKAGING",
    )

    model_config = ConfigDict(populate_by_name=True)
