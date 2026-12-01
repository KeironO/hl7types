"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RGV_O15.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRT import PRT
from ..segments.RXO import RXO

from .RGV_O15_ORDER_DETAIL_SUPPLEMENT import RGV_O15_ORDER_DETAIL_SUPPLEMENT

_PRT = PRT
_RGV_O15_ORDER_DETAIL_SUPPLEMENT = RGV_O15_ORDER_DETAIL_SUPPLEMENT
_RXO = RXO


class RGV_O15_ORDER_DETAIL(HL7Group):
    """HL7 v2 RGV_O15.ORDER_DETAIL group.

    Attributes:
        RXO (RXO): Pharmacy/Treatment Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        ORDER_DETAIL_SUPPLEMENT (Optional[RGV_O15_ORDER_DETAIL_SUPPLEMENT]): optional
    """

    group_name = 'RGV_O15.ORDER_DETAIL'
    version = '2.8.1'
    declared_members = (
        Member('RXO', _RXO, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('ORDER_DETAIL_SUPPLEMENT', _RGV_O15_ORDER_DETAIL_SUPPLEMENT, 3, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXO', _RXO, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ORDER_DETAIL_SUPPLEMENT', _RGV_O15_ORDER_DETAIL_SUPPLEMENT, 3, 0, 1, 'group')),
        )),
    )

    RXO: _RXO = Field(
        title="RXO",
        description="Pharmacy/Treatment Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ORDER_DETAIL_SUPPLEMENT: Optional[_RGV_O15_ORDER_DETAIL_SUPPLEMENT] = Field(
        default=None,
        title="ORDER_DETAIL_SUPPLEMENT",
    )

    model_config = ConfigDict(populate_by_name=True)
