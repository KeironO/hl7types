"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RRG_O16.GIVE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXC import RXC
from ..segments.RXG import RXG
from ..segments.RXR import RXR

from .RRG_O16_TIMING_GIVE import RRG_O16_TIMING_GIVE

_RRG_O16_TIMING_GIVE = RRG_O16_TIMING_GIVE
_RXC = RXC
_RXG = RXG
_RXR = RXR


class RRG_O16_GIVE(HL7Group):
    """HL7 v2 RRG_O16.GIVE group.

    Attributes:
        RXG (RXG): Pharmacy/Treatment Give, required
        TIMING_GIVE (List[RRG_O16_TIMING_GIVE]): required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
    """

    group_name = 'RRG_O16.GIVE'
    version = '2.7.1'
    declared_members = (
        Member('RXG', _RXG, 1, 1, 1, 'segment'),
        Member('TIMING_GIVE', _RRG_O16_TIMING_GIVE, 2, 1, None, 'group'),
        Member('RXR', _RXR, 3, 1, None, 'segment'),
        Member('RXC', _RXC, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXG', _RXG, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('TIMING_GIVE', _RRG_O16_TIMING_GIVE, 2, 1, None, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('RXR', _RXR, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('RXC', _RXC, 4, 0, None, 'segment')),
        )),
    )

    RXG: _RXG = Field(
        title="RXG",
        description="Pharmacy/Treatment Give",
    )

    TIMING_GIVE: List[_RRG_O16_TIMING_GIVE] = Field(
        min_length=1,
        title="TIMING_GIVE",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    RXC: Optional[List[_RXC]] = Field(
        default=None,
        title="RXC",
        description="Pharmacy/Treatment Component Order",
    )

    model_config = ConfigDict(populate_by_name=True)
