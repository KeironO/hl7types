"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RDE_O01.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RXO import RXO
from ..segments.RXR import RXR

from .RDE_O01_COMPONENT import RDE_O01_COMPONENT

_NTE = NTE
_RDE_O01_COMPONENT = RDE_O01_COMPONENT
_RXO = RXO
_RXR = RXR


class RDE_O01_ORDER_DETAIL(HL7Group):
    """HL7 v2 RDE_O01.ORDER_DETAIL group.

    Attributes:
        RXO (RXO): RXO - pharmacy/treatment order segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        RXR (List[RXR]): RXR - pharmacy/treatment route segment, required
        COMPONENT (Optional[RDE_O01_COMPONENT]): optional
    """

    group_name = 'RDE_O01.ORDER_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('RXO', _RXO, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('RXR', _RXR, 3, 1, None, 'segment'),
        Member('COMPONENT', _RDE_O01_COMPONENT, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXO', _RXO, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('RXR', _RXR, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('COMPONENT', _RDE_O01_COMPONENT, 4, 0, 1, 'group')),
        )),
    )

    RXO: _RXO = Field(
        title="RXO",
        description="RXO - pharmacy/treatment order segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="RXR - pharmacy/treatment route segment",
    )

    COMPONENT: Optional[_RDE_O01_COMPONENT] = Field(
        default=None,
        title="COMPONENT",
    )

    model_config = ConfigDict(populate_by_name=True)
