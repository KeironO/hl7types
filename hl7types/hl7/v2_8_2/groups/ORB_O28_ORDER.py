"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORB_O28.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BPO import BPO
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .ORB_O28_TIMING import ORB_O28_TIMING

_BPO = BPO
_ORB_O28_TIMING = ORB_O28_TIMING
_ORC = ORC
_PRT = PRT


class ORB_O28_ORDER(HL7Group):
    """HL7 v2 ORB_O28.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[ORB_O28_TIMING]]): optional
        BPO (Optional[BPO]): Blood product order, optional
    """

    group_name = 'ORB_O28.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _ORB_O28_TIMING, 3, 0, None, 'group'),
        Member('BPO', _BPO, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _ORB_O28_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('BPO', _BPO, 4, 0, 1, 'segment')),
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

    TIMING: Optional[List[_ORB_O28_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    BPO: Optional[_BPO] = Field(
        default=None,
        title="BPO",
        description="Blood product order",
    )

    model_config = ConfigDict(populate_by_name=True)
