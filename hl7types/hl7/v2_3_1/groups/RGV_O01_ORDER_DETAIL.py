"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RGV_O01.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXO import RXO

from .RGV_O01_ORDER_DETAIL_SUPPLEMENT import RGV_O01_ORDER_DETAIL_SUPPLEMENT

_RGV_O01_ORDER_DETAIL_SUPPLEMENT = RGV_O01_ORDER_DETAIL_SUPPLEMENT
_RXO = RXO


class RGV_O01_ORDER_DETAIL(HL7Group):
    """HL7 v2 RGV_O01.ORDER_DETAIL group.

    Attributes:
        RXO (RXO): RXO - pharmacy/treatment order segment, required
        ORDER_DETAIL_SUPPLEMENT (Optional[RGV_O01_ORDER_DETAIL_SUPPLEMENT]): optional
    """

    group_name = 'RGV_O01.ORDER_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('RXO', _RXO, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL_SUPPLEMENT', _RGV_O01_ORDER_DETAIL_SUPPLEMENT, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXO', _RXO, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL_SUPPLEMENT', _RGV_O01_ORDER_DETAIL_SUPPLEMENT, 2, 0, 1, 'group')),
        )),
    )

    RXO: _RXO = Field(
        title="RXO",
        description="RXO - pharmacy/treatment order segment",
    )

    ORDER_DETAIL_SUPPLEMENT: Optional[_RGV_O01_ORDER_DETAIL_SUPPLEMENT] = Field(
        default=None,
        title="ORDER_DETAIL_SUPPLEMENT",
    )

    model_config = ConfigDict(populate_by_name=True)
