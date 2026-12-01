"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: RSP_Z82.ENCODED_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXC import RXC
from ..segments.RXE import RXE
from ..segments.RXR import RXR

_RXC = RXC
_RXE = RXE
_RXR = RXR


class RSP_Z82_ENCODED_ORDER(HL7Group):
    """HL7 v2 RSP_Z82.ENCODED_ORDER group.

    Attributes:
        RXE (RXE): Pharmacy/Treatment Encoded Order, required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
    """

    group_name = 'RSP_Z82.ENCODED_ORDER'
    version = '2.4'
    declared_members = (
        Member('RXE', _RXE, 1, 1, 1, 'segment'),
        Member('RXR', _RXR, 2, 1, None, 'segment'),
        Member('RXC', _RXC, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXE', _RXE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXR', _RXR, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('RXC', _RXC, 3, 0, None, 'segment')),
        )),
    )

    RXE: _RXE = Field(
        title="RXE",
        description="Pharmacy/Treatment Encoded Order",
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
