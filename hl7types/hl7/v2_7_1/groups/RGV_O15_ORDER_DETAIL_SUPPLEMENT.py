"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RGV_O15.ORDER_DETAIL_SUPPLEMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RXR import RXR

from .RGV_O15_COMPONENTS import RGV_O15_COMPONENTS

_NTE = NTE
_RGV_O15_COMPONENTS = RGV_O15_COMPONENTS
_RXR = RXR


class RGV_O15_ORDER_DETAIL_SUPPLEMENT(HL7Group):
    """HL7 v2 RGV_O15.ORDER_DETAIL_SUPPLEMENT group.

    Attributes:
        NTE (List[NTE]): Notes and Comments, required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        COMPONENTS (Optional[List[RGV_O15_COMPONENTS]]): optional
    """

    group_name = 'RGV_O15.ORDER_DETAIL_SUPPLEMENT'
    version = '2.7.1'
    declared_members = (
        Member('NTE', _NTE, 1, 1, None, 'segment'),
        Member('RXR', _RXR, 2, 1, None, 'segment'),
        Member('COMPONENTS', _RGV_O15_COMPONENTS, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('NTE', _NTE, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXR', _RXR, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('COMPONENTS', _RGV_O15_COMPONENTS, 3, 0, None, 'group')),
        )),
    )

    NTE: List[_NTE] = Field(
        min_length=1,
        title="NTE",
        description="Notes and Comments",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    COMPONENTS: Optional[List[_RGV_O15_COMPONENTS]] = Field(
        default=None,
        title="COMPONENTS",
    )

    model_config = ConfigDict(populate_by_name=True)
