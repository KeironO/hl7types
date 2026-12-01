"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RGV_O01.COMPONENTS
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RXC import RXC

_NTE = NTE
_RXC = RXC


class RGV_O01_COMPONENTS(HL7Group):
    """HL7 v2 RGV_O01.COMPONENTS group.

    Attributes:
        RXC (List[RXC]): RXC - pharmacy/treatment component order segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    group_name = 'RGV_O01.COMPONENTS'
    version = '2.3.1'
    declared_members = (
        Member('RXC', _RXC, 1, 1, None, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('RXC', _RXC, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    RXC: List[_RXC] = Field(
        min_length=1,
        title="RXC",
        description="RXC - pharmacy/treatment component order segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
