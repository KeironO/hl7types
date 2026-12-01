"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8
Class: RDE_O11.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PRT import PRT
from ..segments.RXO import RXO
from ..segments.RXR import RXR

from .RDE_O11_COMPONENTS import RDE_O11_COMPONENTS

_NTE = NTE
_PRT = PRT
_RDE_O11_COMPONENTS = RDE_O11_COMPONENTS
_RXO = RXO
_RXR = RXR


class RDE_O11_ORDER_DETAIL(HL7Group):
    """HL7 v2 RDE_O11.ORDER_DETAIL group.

    Attributes:
        RXO (RXO): Pharmacy/Treatment Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        COMPONENTS (Optional[List[RDE_O11_COMPONENTS]]): optional
    """

    group_name = 'RDE_O11.ORDER_DETAIL'
    version = '2.8'
    declared_members = (
        Member('RXO', _RXO, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('RXR', _RXR, 4, 1, None, 'segment'),
        Member('COMPONENTS', _RDE_O11_COMPONENTS, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXO', _RXO, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('RXR', _RXR, 4, 1, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('COMPONENTS', _RDE_O11_COMPONENTS, 5, 0, None, 'group')),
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

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    COMPONENTS: Optional[List[_RDE_O11_COMPONENTS]] = Field(
        default=None,
        title="COMPONENTS",
    )

    model_config = ConfigDict(populate_by_name=True)
