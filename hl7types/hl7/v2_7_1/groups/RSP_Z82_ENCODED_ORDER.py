"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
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

from .RSP_Z82_TIMING_ENCODED import RSP_Z82_TIMING_ENCODED

_RSP_Z82_TIMING_ENCODED = RSP_Z82_TIMING_ENCODED
_RXC = RXC
_RXE = RXE
_RXR = RXR


class RSP_Z82_ENCODED_ORDER(HL7Group):
    """HL7 v2 RSP_Z82.ENCODED_ORDER group.

    Attributes:
        RXE (RXE): Pharmacy/Treatment Encoded Order, required
        TIMING_ENCODED (Optional[List[RSP_Z82_TIMING_ENCODED]]): optional
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
    """

    group_name = 'RSP_Z82.ENCODED_ORDER'
    version = '2.7.1'
    declared_members = (
        Member('RXE', _RXE, 1, 1, 1, 'segment'),
        Member('TIMING_ENCODED', _RSP_Z82_TIMING_ENCODED, 2, 0, None, 'group'),
        Member('RXR', _RXR, 3, 1, None, 'segment'),
        Member('RXC', _RXC, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXE', _RXE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING_ENCODED', _RSP_Z82_TIMING_ENCODED, 2, 0, None, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('RXR', _RXR, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('RXC', _RXC, 4, 0, None, 'segment')),
        )),
    )

    RXE: _RXE = Field(
        title="RXE",
        description="Pharmacy/Treatment Encoded Order",
    )

    TIMING_ENCODED: Optional[List[_RSP_Z82_TIMING_ENCODED]] = Field(
        default=None,
        title="TIMING_ENCODED",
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
