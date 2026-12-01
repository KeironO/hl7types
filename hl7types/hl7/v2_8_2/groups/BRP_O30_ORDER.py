"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: BRP_O30.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BPO import BPO
from ..segments.BPX import BPX
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .BRP_O30_TIMING import BRP_O30_TIMING

_BPO = BPO
_BPX = BPX
_BRP_O30_TIMING = BRP_O30_TIMING
_ORC = ORC
_PRT = PRT


class BRP_O30_ORDER(HL7Group):
    """HL7 v2 BRP_O30.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[BRP_O30_TIMING]]): optional
        BPO (Optional[BPO]): Blood product order, optional
        BPX (Optional[List[BPX]]): Blood product dispense status, optional
    """

    group_name = 'BRP_O30.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _BRP_O30_TIMING, 3, 0, None, 'group'),
        Member('BPO', _BPO, 4, 0, 1, 'segment'),
        Member('BPX', _BPX, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _BRP_O30_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('BPO', _BPO, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('BPX', _BPX, 5, 0, None, 'segment')),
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

    TIMING: Optional[List[_BRP_O30_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    BPO: Optional[_BPO] = Field(
        default=None,
        title="BPO",
        description="Blood product order",
    )

    BPX: Optional[List[_BPX]] = Field(
        default=None,
        title="BPX",
        description="Blood product dispense status",
    )

    model_config = ConfigDict(populate_by_name=True)
