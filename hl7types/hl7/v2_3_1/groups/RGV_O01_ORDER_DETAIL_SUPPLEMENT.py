"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RGV_O01.ORDER_DETAIL_SUPPLEMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RXR import RXR

from .RGV_O01_COMPONENTS import RGV_O01_COMPONENTS

_NTE = NTE
_RGV_O01_COMPONENTS = RGV_O01_COMPONENTS
_RXR = RXR


class RGV_O01_ORDER_DETAIL_SUPPLEMENT(HL7Group):
    """HL7 v2 RGV_O01.ORDER_DETAIL_SUPPLEMENT group.

    Attributes:
        NTE (List[NTE]): NTE - notes and comments segment, required
        RXR (List[RXR]): RXR - pharmacy/treatment route segment, required
        COMPONENTS (Optional[RGV_O01_COMPONENTS]): optional
    """

    group_name = 'RGV_O01.ORDER_DETAIL_SUPPLEMENT'
    version = '2.3.1'
    declared_members = (
        Member('NTE', _NTE, 1, 1, None, 'segment'),
        Member('RXR', _RXR, 2, 1, None, 'segment'),
        Member('COMPONENTS', _RGV_O01_COMPONENTS, 3, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('NTE', _NTE, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXR', _RXR, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('COMPONENTS', _RGV_O01_COMPONENTS, 3, 0, 1, 'group')),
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

    COMPONENTS: Optional[_RGV_O01_COMPONENTS] = Field(
        default=None,
        title="COMPONENTS",
    )

    model_config = ConfigDict(populate_by_name=True)
