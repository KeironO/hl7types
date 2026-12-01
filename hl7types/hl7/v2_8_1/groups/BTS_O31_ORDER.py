"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: BTS_O31.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BPO import BPO
from ..segments.NTE import NTE
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .BTS_O31_PRODUCT_STATUS import BTS_O31_PRODUCT_STATUS
from .BTS_O31_TIMING import BTS_O31_TIMING

_BPO = BPO
_BTS_O31_PRODUCT_STATUS = BTS_O31_PRODUCT_STATUS
_BTS_O31_TIMING = BTS_O31_TIMING
_NTE = NTE
_ORC = ORC
_PRT = PRT


class BTS_O31_ORDER(HL7Group):
    """HL7 v2 BTS_O31.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[BTS_O31_TIMING]]): optional
        BPO (BPO): Blood product order, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PRODUCT_STATUS (Optional[List[BTS_O31_PRODUCT_STATUS]]): optional
    """

    group_name = 'BTS_O31.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _BTS_O31_TIMING, 3, 0, None, 'group'),
        Member('BPO', _BPO, 4, 1, 1, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('PRODUCT_STATUS', _BTS_O31_PRODUCT_STATUS, 6, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _BTS_O31_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, 1, member=Member('BPO', _BPO, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRODUCT_STATUS', _BTS_O31_PRODUCT_STATUS, 6, 0, None, 'group')),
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

    TIMING: Optional[List[_BTS_O31_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    BPO: _BPO = Field(
        title="BPO",
        description="Blood product order",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PRODUCT_STATUS: Optional[List[_BTS_O31_PRODUCT_STATUS]] = Field(
        default=None,
        title="PRODUCT_STATUS",
    )

    model_config = ConfigDict(populate_by_name=True)
