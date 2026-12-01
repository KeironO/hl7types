"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RDS_O13.ENCODING
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PRT import PRT
from ..segments.RXC import RXC
from ..segments.RXE import RXE
from ..segments.RXR import RXR

from .RDS_O13_TIMING_ENCODED import RDS_O13_TIMING_ENCODED

_NTE = NTE
_PRT = PRT
_RDS_O13_TIMING_ENCODED = RDS_O13_TIMING_ENCODED
_RXC = RXC
_RXE = RXE
_RXR = RXR


class RDS_O13_ENCODING(HL7Group):
    """HL7 v2 RDS_O13.ENCODING group.

    Attributes:
        RXE (RXE): Pharmacy/Treatment Encoded Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        TIMING_ENCODED (List[RDS_O13_TIMING_ENCODED]): required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
    """

    group_name = 'RDS_O13.ENCODING'
    version = '2.8.1'
    declared_members = (
        Member('RXE', _RXE, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('TIMING_ENCODED', _RDS_O13_TIMING_ENCODED, 4, 1, None, 'group'),
        Member('RXR', _RXR, 5, 1, None, 'segment'),
        Member('RXC', _RXC, 6, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXE', _RXE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('TIMING_ENCODED', _RDS_O13_TIMING_ENCODED, 4, 1, None, 'group')),
            Particle('member', (1, 5), 1, None, member=Member('RXR', _RXR, 5, 1, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('RXC', _RXC, 6, 0, None, 'segment')),
        )),
    )

    RXE: _RXE = Field(
        title="RXE",
        description="Pharmacy/Treatment Encoded Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    TIMING_ENCODED: List[_RDS_O13_TIMING_ENCODED] = Field(
        min_length=1,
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
