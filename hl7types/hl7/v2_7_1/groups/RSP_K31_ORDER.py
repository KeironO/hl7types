"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RSP_K31.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.RXC import RXC
from ..segments.RXD import RXD
from ..segments.RXR import RXR

from .RSP_K31_ENCODING import RSP_K31_ENCODING
from .RSP_K31_OBSERVATION import RSP_K31_OBSERVATION
from .RSP_K31_ORDER_DETAIL import RSP_K31_ORDER_DETAIL
from .RSP_K31_TIMING import RSP_K31_TIMING

_ORC = ORC
_PRT = PRT
_RSP_K31_ENCODING = RSP_K31_ENCODING
_RSP_K31_OBSERVATION = RSP_K31_OBSERVATION
_RSP_K31_ORDER_DETAIL = RSP_K31_ORDER_DETAIL
_RSP_K31_TIMING = RSP_K31_TIMING
_RXC = RXC
_RXD = RXD
_RXR = RXR


class RSP_K31_ORDER(HL7Group):
    """HL7 v2 RSP_K31.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIMING (Optional[List[RSP_K31_TIMING]]): optional
        ORDER_DETAIL (Optional[RSP_K31_ORDER_DETAIL]): optional
        ENCODING (Optional[RSP_K31_ENCODING]): optional
        RXD (RXD): Pharmacy/Treatment Dispense, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
        OBSERVATION (Optional[List[RSP_K31_OBSERVATION]]): optional
    """

    group_name = 'RSP_K31.ORDER'
    version = '2.7.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIMING', _RSP_K31_TIMING, 2, 0, None, 'group'),
        Member('ORDER_DETAIL', _RSP_K31_ORDER_DETAIL, 3, 0, 1, 'group'),
        Member('ENCODING', _RSP_K31_ENCODING, 4, 0, 1, 'group'),
        Member('RXD', _RXD, 5, 1, 1, 'segment'),
        Member('PRT', _PRT, 6, 0, None, 'segment'),
        Member('RXR', _RXR, 7, 1, None, 'segment'),
        Member('RXC', _RXC, 8, 0, None, 'segment'),
        Member('OBSERVATION', _RSP_K31_OBSERVATION, 9, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING', _RSP_K31_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('ORDER_DETAIL', _RSP_K31_ORDER_DETAIL, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ENCODING', _RSP_K31_ENCODING, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('RXD', _RXD, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRT', _PRT, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 1, None, member=Member('RXR', _RXR, 7, 1, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('RXC', _RXC, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('OBSERVATION', _RSP_K31_OBSERVATION, 9, 0, None, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIMING: Optional[List[_RSP_K31_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ORDER_DETAIL: Optional[_RSP_K31_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODING: Optional[_RSP_K31_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    RXD: _RXD = Field(
        title="RXD",
        description="Pharmacy/Treatment Dispense",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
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

    OBSERVATION: Optional[List[_RSP_K31_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
