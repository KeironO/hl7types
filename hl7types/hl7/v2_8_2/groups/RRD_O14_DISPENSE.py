"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RRD_O14.DISPENSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RXC import RXC
from ..segments.RXD import RXD
from ..segments.RXR import RXR

_NTE = NTE
_RXC = RXC
_RXD = RXD
_RXR = RXR


class RRD_O14_DISPENSE(HL7Group):
    """HL7 v2 RRD_O14.DISPENSE group.

    Attributes:
        RXD (RXD): Pharmacy/Treatment Dispense, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
    """

    group_name = 'RRD_O14.DISPENSE'
    version = '2.8.2'
    declared_members = (
        Member('RXD', _RXD, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('RXR', _RXR, 3, 1, None, 'segment'),
        Member('RXC', _RXC, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXD', _RXD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('RXR', _RXR, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('RXC', _RXC, 4, 0, None, 'segment')),
        )),
    )

    RXD: _RXD = Field(
        title="RXD",
        description="Pharmacy/Treatment Dispense",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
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
