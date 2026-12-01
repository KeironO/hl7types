"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: MFN_M16.PACKAGING
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PCE import PCE
from ..segments.PKG import PKG

_PCE = PCE
_PKG = PKG


class MFN_M16_PACKAGING(HL7Group):
    """HL7 v2 MFN_M16.PACKAGING group.

    Attributes:
        PKG (PKG): Item Packaging, required
        PCE (Optional[List[PCE]]): Patient Charge Cost Center Exceptions, optional
    """

    group_name = 'MFN_M16.PACKAGING'
    version = '2.7.1'
    declared_members = (
        Member('PKG', _PKG, 1, 1, 1, 'segment'),
        Member('PCE', _PCE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PKG', _PKG, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PCE', _PCE, 2, 0, None, 'segment')),
        )),
    )

    PKG: _PKG = Field(
        title="PKG",
        description="Item Packaging",
    )

    PCE: Optional[List[_PCE]] = Field(
        default=None,
        title="PCE",
        description="Patient Charge Cost Center Exceptions",
    )

    model_config = ConfigDict(populate_by_name=True)
