"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORP_O10.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .ORP_O10_ORDER_DETAIL import ORP_O10_ORDER_DETAIL
from .ORP_O10_TIMING import ORP_O10_TIMING

_ORC = ORC
_ORP_O10_ORDER_DETAIL = ORP_O10_ORDER_DETAIL
_ORP_O10_TIMING = ORP_O10_TIMING
_PRT = PRT


class ORP_O10_ORDER(HL7Group):
    """HL7 v2 ORP_O10.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[ORP_O10_TIMING]]): optional
        ORDER_DETAIL (Optional[ORP_O10_ORDER_DETAIL]): optional
    """

    group_name = 'ORP_O10.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _ORP_O10_TIMING, 3, 0, None, 'group'),
        Member('ORDER_DETAIL', _ORP_O10_ORDER_DETAIL, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _ORP_O10_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ORDER_DETAIL', _ORP_O10_ORDER_DETAIL, 4, 0, 1, 'group')),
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

    TIMING: Optional[List[_ORP_O10_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ORDER_DETAIL: Optional[_ORP_O10_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
