"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RGV_O15.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .RGV_O15_ENCODING import RGV_O15_ENCODING
from .RGV_O15_GIVE import RGV_O15_GIVE
from .RGV_O15_ORDER_DETAIL import RGV_O15_ORDER_DETAIL
from .RGV_O15_TIMING import RGV_O15_TIMING

_ORC = ORC
_PRT = PRT
_RGV_O15_ENCODING = RGV_O15_ENCODING
_RGV_O15_GIVE = RGV_O15_GIVE
_RGV_O15_ORDER_DETAIL = RGV_O15_ORDER_DETAIL
_RGV_O15_TIMING = RGV_O15_TIMING


class RGV_O15_ORDER(HL7Group):
    """HL7 v2 RGV_O15.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[RGV_O15_TIMING]]): optional
        ORDER_DETAIL (Optional[RGV_O15_ORDER_DETAIL]): optional
        ENCODING (Optional[RGV_O15_ENCODING]): optional
        GIVE (List[RGV_O15_GIVE]): required
    """

    group_name = 'RGV_O15.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _RGV_O15_TIMING, 3, 0, None, 'group'),
        Member('ORDER_DETAIL', _RGV_O15_ORDER_DETAIL, 4, 0, 1, 'group'),
        Member('ENCODING', _RGV_O15_ENCODING, 5, 0, 1, 'group'),
        Member('GIVE', _RGV_O15_GIVE, 6, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _RGV_O15_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ORDER_DETAIL', _RGV_O15_ORDER_DETAIL, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('ENCODING', _RGV_O15_ENCODING, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('GIVE', _RGV_O15_GIVE, 6, 1, None, 'group')),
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

    TIMING: Optional[List[_RGV_O15_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ORDER_DETAIL: Optional[_RGV_O15_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODING: Optional[_RGV_O15_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    GIVE: List[_RGV_O15_GIVE] = Field(
        min_length=1,
        title="GIVE",
    )

    model_config = ConfigDict(populate_by_name=True)
