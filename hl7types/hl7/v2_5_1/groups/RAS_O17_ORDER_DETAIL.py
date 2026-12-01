"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RAS_O17.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXO import RXO

from .RAS_O17_ORDER_DETAIL_SUPPLEMENT import RAS_O17_ORDER_DETAIL_SUPPLEMENT

_RAS_O17_ORDER_DETAIL_SUPPLEMENT = RAS_O17_ORDER_DETAIL_SUPPLEMENT
_RXO = RXO


class RAS_O17_ORDER_DETAIL(HL7Group):
    """HL7 v2 RAS_O17.ORDER_DETAIL group.

    Attributes:
        RXO (RXO): Pharmacy/Treatment Order, required
        ORDER_DETAIL_SUPPLEMENT (Optional[RAS_O17_ORDER_DETAIL_SUPPLEMENT]): optional
    """

    group_name = 'RAS_O17.ORDER_DETAIL'
    version = '2.5.1'
    declared_members = (
        Member('RXO', _RXO, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL_SUPPLEMENT', _RAS_O17_ORDER_DETAIL_SUPPLEMENT, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXO', _RXO, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL_SUPPLEMENT', _RAS_O17_ORDER_DETAIL_SUPPLEMENT, 2, 0, 1, 'group')),
        )),
    )

    RXO: _RXO = Field(
        title="RXO",
        description="Pharmacy/Treatment Order",
    )

    ORDER_DETAIL_SUPPLEMENT: Optional[_RAS_O17_ORDER_DETAIL_SUPPLEMENT] = Field(
        default=None,
        title="ORDER_DETAIL_SUPPLEMENT",
    )

    model_config = ConfigDict(populate_by_name=True)
