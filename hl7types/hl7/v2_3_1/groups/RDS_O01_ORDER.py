"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RDS_O01.ORDER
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

from .RDS_O01_ENCODING import RDS_O01_ENCODING
from .RDS_O01_OBSERVATION import RDS_O01_OBSERVATION
from .RDS_O01_ORDER_DETAIL import RDS_O01_ORDER_DETAIL

_ORC = ORC
_RDS_O01_ENCODING = RDS_O01_ENCODING
_RDS_O01_OBSERVATION = RDS_O01_OBSERVATION
_RDS_O01_ORDER_DETAIL = RDS_O01_ORDER_DETAIL
_RXC = RXC
_RXD = RXD
_RXR = RXR


class RDS_O01_ORDER(HL7Group):
    """HL7 v2 RDS_O01.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        ORDER_DETAIL (Optional[RDS_O01_ORDER_DETAIL]): optional
        ENCODING (Optional[RDS_O01_ENCODING]): optional
        RXD (RXD): RXD - pharmacy/treatment dispense segment, required
        RXR (List[RXR]): RXR - pharmacy/treatment route segment, required
        RXC (Optional[List[RXC]]): RXC - pharmacy/treatment component order segment, optional
        OBSERVATION (Optional[List[RDS_O01_OBSERVATION]]): optional
    """

    group_name = 'RDS_O01.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL', _RDS_O01_ORDER_DETAIL, 2, 0, 1, 'group'),
        Member('ENCODING', _RDS_O01_ENCODING, 3, 0, 1, 'group'),
        Member('RXD', _RXD, 4, 1, 1, 'segment'),
        Member('RXR', _RXR, 5, 1, None, 'segment'),
        Member('RXC', _RXC, 6, 0, None, 'segment'),
        Member('OBSERVATION', _RDS_O01_OBSERVATION, 7, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL', _RDS_O01_ORDER_DETAIL, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('ENCODING', _RDS_O01_ENCODING, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, 1, member=Member('RXD', _RXD, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('RXR', _RXR, 5, 1, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('RXC', _RXC, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('OBSERVATION', _RDS_O01_OBSERVATION, 7, 0, None, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    ORDER_DETAIL: Optional[_RDS_O01_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODING: Optional[_RDS_O01_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    RXD: _RXD = Field(
        title="RXD",
        description="RXD - pharmacy/treatment dispense segment",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="RXR - pharmacy/treatment route segment",
    )

    RXC: Optional[List[_RXC]] = Field(
        default=None,
        title="RXC",
        description="RXC - pharmacy/treatment component order segment",
    )

    OBSERVATION: Optional[List[_RDS_O01_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
