"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: RDE_O01.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.ORC import ORC
from ..segments.RXC import RXC
from ..segments.RXE import RXE
from ..segments.RXR import RXR

from .RDE_O01_OBSERVATION import RDE_O01_OBSERVATION
from .RDE_O01_ORDER_DETAIL import RDE_O01_ORDER_DETAIL

_CTI = CTI
_ORC = ORC
_RDE_O01_OBSERVATION = RDE_O01_OBSERVATION
_RDE_O01_ORDER_DETAIL = RDE_O01_ORDER_DETAIL
_RXC = RXC
_RXE = RXE
_RXR = RXR


class RDE_O01_ORDER(HL7Group):
    """HL7 v2 RDE_O01.ORDER group.

    Attributes:
        ORC (ORC): Common order segment, required
        ORDER_DETAIL (Optional[RDE_O01_ORDER_DETAIL]): optional
        RXE (RXE): Pharmacy encoded order segment, required
        RXR (List[RXR]): Pharmacy route segment, required
        RXC (Optional[List[RXC]]): Pharmacy component order segment, optional
        OBSERVATION (List[RDE_O01_OBSERVATION]): required
        CTI (Optional[CTI]): Clinical Trial Identification, optional
    """

    group_name = 'RDE_O01.ORDER'
    version = '2.3'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL', _RDE_O01_ORDER_DETAIL, 2, 0, 1, 'group'),
        Member('RXE', _RXE, 3, 1, 1, 'segment'),
        Member('RXR', _RXR, 4, 1, None, 'segment'),
        Member('RXC', _RXC, 5, 0, None, 'segment'),
        Member('OBSERVATION', _RDE_O01_OBSERVATION, 6, 1, None, 'group'),
        Member('CTI', _CTI, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL', _RDE_O01_ORDER_DETAIL, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 1, 1, member=Member('RXE', _RXE, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('RXR', _RXR, 4, 1, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('RXC', _RXC, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('OBSERVATION', _RDE_O01_OBSERVATION, 6, 1, None, 'group')),
            Particle('member', (1, 7), 0, 1, member=Member('CTI', _CTI, 7, 0, 1, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common order segment",
    )

    ORDER_DETAIL: Optional[_RDE_O01_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    RXE: _RXE = Field(
        title="RXE",
        description="Pharmacy encoded order segment",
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

    OBSERVATION: List[_RDE_O01_OBSERVATION] = Field(
        min_length=1,
        title="OBSERVATION",
    )

    CTI: Optional[_CTI] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
