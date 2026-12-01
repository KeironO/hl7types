"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_Z88.COMMON_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.RXC import RXC
from ..segments.RXD import RXD
from ..segments.RXR import RXR

from .RSP_Z88_OBSERVATION import RSP_Z88_OBSERVATION
from .RSP_Z88_ORDER_DETAIL import RSP_Z88_ORDER_DETAIL
from .RSP_Z88_ORDER_ENCODED import RSP_Z88_ORDER_ENCODED
from .RSP_Z88_TIMING import RSP_Z88_TIMING

_ORC = ORC
_RSP_Z88_OBSERVATION = RSP_Z88_OBSERVATION
_RSP_Z88_ORDER_DETAIL = RSP_Z88_ORDER_DETAIL
_RSP_Z88_ORDER_ENCODED = RSP_Z88_ORDER_ENCODED
_RSP_Z88_TIMING = RSP_Z88_TIMING
_RXC = RXC
_RXD = RXD
_RXR = RXR


class RSP_Z88_COMMON_ORDER(HL7Group):
    """HL7 v2 RSP_Z88.COMMON_ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIMING (Optional[List[RSP_Z88_TIMING]]): optional
        ORDER_DETAIL (Optional[RSP_Z88_ORDER_DETAIL]): optional
        ORDER_ENCODED (Optional[RSP_Z88_ORDER_ENCODED]): optional
        RXD (RXD): Pharmacy/Treatment Dispense, required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
        OBSERVATION (List[RSP_Z88_OBSERVATION]): required
    """

    group_name = 'RSP_Z88.COMMON_ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIMING', _RSP_Z88_TIMING, 2, 0, None, 'group'),
        Member('ORDER_DETAIL', _RSP_Z88_ORDER_DETAIL, 3, 0, 1, 'group'),
        Member('ORDER_ENCODED', _RSP_Z88_ORDER_ENCODED, 4, 0, 1, 'group'),
        Member('RXD', _RXD, 5, 1, 1, 'segment'),
        Member('RXR', _RXR, 6, 1, None, 'segment'),
        Member('RXC', _RXC, 7, 0, None, 'segment'),
        Member('OBSERVATION', _RSP_Z88_OBSERVATION, 8, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING', _RSP_Z88_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('ORDER_DETAIL', _RSP_Z88_ORDER_DETAIL, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ORDER_ENCODED', _RSP_Z88_ORDER_ENCODED, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('RXD', _RXD, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('RXR', _RXR, 6, 1, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('RXC', _RXC, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 1, None, member=Member('OBSERVATION', _RSP_Z88_OBSERVATION, 8, 1, None, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIMING: Optional[List[_RSP_Z88_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ORDER_DETAIL: Optional[_RSP_Z88_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ORDER_ENCODED: Optional[_RSP_Z88_ORDER_ENCODED] = Field(
        default=None,
        title="ORDER_ENCODED",
    )

    RXD: _RXD = Field(
        title="RXD",
        description="Pharmacy/Treatment Dispense",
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

    OBSERVATION: List[_RSP_Z88_OBSERVATION] = Field(
        min_length=1,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
