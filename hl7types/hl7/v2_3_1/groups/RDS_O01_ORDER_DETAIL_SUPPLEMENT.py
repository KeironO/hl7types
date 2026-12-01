"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RDS_O01.ORDER_DETAIL_SUPPLEMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RXR import RXR

from .RDS_O01_COMPONENT import RDS_O01_COMPONENT

_NTE = NTE
_RDS_O01_COMPONENT = RDS_O01_COMPONENT
_RXR = RXR


class RDS_O01_ORDER_DETAIL_SUPPLEMENT(HL7Group):
    """HL7 v2 RDS_O01.ORDER_DETAIL_SUPPLEMENT group.

    Attributes:
        NTE (List[NTE]): NTE - notes and comments segment, required
        RXR (List[RXR]): RXR - pharmacy/treatment route segment, required
        COMPONENT (Optional[RDS_O01_COMPONENT]): optional
    """

    group_name = 'RDS_O01.ORDER_DETAIL_SUPPLEMENT'
    version = '2.3.1'
    declared_members = (
        Member('NTE', _NTE, 1, 1, None, 'segment'),
        Member('RXR', _RXR, 2, 1, None, 'segment'),
        Member('COMPONENT', _RDS_O01_COMPONENT, 3, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('NTE', _NTE, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXR', _RXR, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('COMPONENT', _RDS_O01_COMPONENT, 3, 0, 1, 'group')),
        )),
    )

    NTE: List[_NTE] = Field(
        min_length=1,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="RXR - pharmacy/treatment route segment",
    )

    COMPONENT: Optional[_RDS_O01_COMPONENT] = Field(
        default=None,
        title="COMPONENT",
    )

    model_config = ConfigDict(populate_by_name=True)
