"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_Z88.COMPONENT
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


class RSP_Z88_COMPONENT(HL7Group):
    """HL7 v2 RSP_Z88.COMPONENT group.

    Attributes:
        RXC (List[RXC]): Pharmacy/Treatment Component Order, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'RSP_Z88.COMPONENT'
    version = '2.8.1'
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
        description="Pharmacy/Treatment Component Order",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
