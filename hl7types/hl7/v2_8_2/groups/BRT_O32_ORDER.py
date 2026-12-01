"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: BRT_O32.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BPO import BPO
from ..segments.BTX import BTX
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .BRT_O32_TIMING import BRT_O32_TIMING

_BPO = BPO
_BRT_O32_TIMING = BRT_O32_TIMING
_BTX = BTX
_ORC = ORC
_PRT = PRT


class BRT_O32_ORDER(HL7Group):
    """HL7 v2 BRT_O32.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[BRT_O32_TIMING]]): optional
        BPO (Optional[BPO]): Blood product order, optional
        BTX (Optional[List[BTX]]): Blood Product Transfusion/Disposition, optional
    """

    group_name = 'BRT_O32.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _BRT_O32_TIMING, 3, 0, None, 'group'),
        Member('BPO', _BPO, 4, 0, 1, 'segment'),
        Member('BTX', _BTX, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _BRT_O32_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('BPO', _BPO, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('BTX', _BTX, 5, 0, None, 'segment')),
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

    TIMING: Optional[List[_BRT_O32_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    BPO: Optional[_BPO] = Field(
        default=None,
        title="BPO",
        description="Blood product order",
    )

    BTX: Optional[List[_BTX]] = Field(
        default=None,
        title="BTX",
        description="Blood Product Transfusion/Disposition",
    )

    model_config = ConfigDict(populate_by_name=True)
