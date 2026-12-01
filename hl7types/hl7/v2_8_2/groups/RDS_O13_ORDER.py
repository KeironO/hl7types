"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RDS_O13.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CDO import CDO
from ..segments.FT1 import FT1
from ..segments.NTE import NTE
from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.RXC import RXC
from ..segments.RXD import RXD
from ..segments.RXR import RXR

from .RDS_O13_ENCODING import RDS_O13_ENCODING
from .RDS_O13_OBSERVATION import RDS_O13_OBSERVATION
from .RDS_O13_ORDER_DETAIL import RDS_O13_ORDER_DETAIL
from .RDS_O13_TIMING import RDS_O13_TIMING

_CDO = CDO
_FT1 = FT1
_NTE = NTE
_ORC = ORC
_PRT = PRT
_RDS_O13_ENCODING = RDS_O13_ENCODING
_RDS_O13_OBSERVATION = RDS_O13_OBSERVATION
_RDS_O13_ORDER_DETAIL = RDS_O13_ORDER_DETAIL
_RDS_O13_TIMING = RDS_O13_TIMING
_RXC = RXC
_RXD = RXD
_RXR = RXR


class RDS_O13_ORDER(HL7Group):
    """HL7 v2 RDS_O13.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[RDS_O13_TIMING]]): optional
        ORDER_DETAIL (Optional[RDS_O13_ORDER_DETAIL]): optional
        ENCODING (Optional[RDS_O13_ENCODING]): optional
        RXD (RXD): Pharmacy/Treatment Dispense, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
        CDO (Optional[List[CDO]]): Cumulative Dosage, optional
        OBSERVATION (Optional[List[RDS_O13_OBSERVATION]]): optional
        FT1 (Optional[List[FT1]]): Financial Transaction, optional
    """

    group_name = 'RDS_O13.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _RDS_O13_TIMING, 3, 0, None, 'group'),
        Member('ORDER_DETAIL', _RDS_O13_ORDER_DETAIL, 4, 0, 1, 'group'),
        Member('ENCODING', _RDS_O13_ENCODING, 5, 0, 1, 'group'),
        Member('RXD', _RXD, 6, 1, 1, 'segment'),
        Member('NTE', _NTE, 7, 0, None, 'segment'),
        Member('RXR', _RXR, 8, 1, None, 'segment'),
        Member('RXC', _RXC, 9, 0, None, 'segment'),
        Member('CDO', _CDO, 10, 0, None, 'segment'),
        Member('OBSERVATION', _RDS_O13_OBSERVATION, 11, 0, None, 'group'),
        Member('FT1', _FT1, 12, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _RDS_O13_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ORDER_DETAIL', _RDS_O13_ORDER_DETAIL, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('ENCODING', _RDS_O13_ENCODING, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 1, 1, member=Member('RXD', _RXD, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('PRT', _PRT, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('NTE', _NTE, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 1, None, member=Member('RXR', _RXR, 9, 1, None, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('RXC', _RXC, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('CDO', _CDO, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('OBSERVATION', _RDS_O13_OBSERVATION, 12, 0, None, 'group')),
            Particle('member', (1, 13), 0, None, member=Member('FT1', _FT1, 13, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    TIMING: Optional[List[_RDS_O13_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ORDER_DETAIL: Optional[_RDS_O13_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODING: Optional[_RDS_O13_ENCODING] = Field(
        default=None,
        title="ENCODING",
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

    CDO: Optional[List[_CDO]] = Field(
        default=None,
        title="CDO",
        description="Cumulative Dosage",
    )

    OBSERVATION: Optional[List[_RDS_O13_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    FT1: Optional[List[_FT1]] = Field(
        default=None,
        title="FT1",
        description="Financial Transaction",
    )

    model_config = ConfigDict(populate_by_name=True)
