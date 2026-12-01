"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: ROR_ROR.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.RXC import RXC
from ..segments.RXO import RXO
from ..segments.RXR import RXR

_ORC = ORC
_RXC = RXC
_RXO = RXO
_RXR = RXR


class ROR_ROR_ORDER(HL7Group):
    """HL7 v2 ROR_ROR.ORDER group.

    Attributes:
        ORC (ORC): Common order segment, required
        RXO (RXO): Pharmacy prescription order segment, required
        RXR (List[RXR]): Pharmacy route segment, required
        RXC (Optional[List[RXC]]): Pharmacy component order segment, optional
    """

    group_name = 'ROR_ROR.ORDER'
    version = '2.3'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('RXO', _RXO, 2, 1, 1, 'segment'),
        Member('RXR', _RXR, 3, 1, None, 'segment'),
        Member('RXC', _RXC, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RXO', _RXO, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('RXR', _RXR, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('RXC', _RXC, 4, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common order segment",
    )

    RXO: _RXO = Field(
        title="RXO",
        description="Pharmacy prescription order segment",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="Pharmacy route segment",
    )

    RXC: Optional[List[_RXC]] = Field(
        default=None,
        title="RXC",
        description="Pharmacy component order segment",
    )

    model_config = ConfigDict(populate_by_name=True)
