"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RDS_O13.ORDER_DETAIL_SUPPLEMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RXR import RXR

from .RDS_O13_COMPONENT import RDS_O13_COMPONENT

_NTE = NTE
_RDS_O13_COMPONENT = RDS_O13_COMPONENT
_RXR = RXR


class RDS_O13_ORDER_DETAIL_SUPPLEMENT(HL7Group):
    """HL7 v2 RDS_O13.ORDER_DETAIL_SUPPLEMENT group.

    Attributes:
        NTE (List[NTE]): Notes and Comments, required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        COMPONENT (Optional[List[RDS_O13_COMPONENT]]): optional
    """

    group_name = 'RDS_O13.ORDER_DETAIL_SUPPLEMENT'
    version = '2.5.1'
    declared_members = (
        Member('NTE', _NTE, 1, 1, None, 'segment'),
        Member('RXR', _RXR, 2, 1, None, 'segment'),
        Member('COMPONENT', _RDS_O13_COMPONENT, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('NTE', _NTE, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXR', _RXR, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('COMPONENT', _RDS_O13_COMPONENT, 3, 0, None, 'group')),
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

    COMPONENT: Optional[List[_RDS_O13_COMPONENT]] = Field(
        default=None,
        title="COMPONENT",
    )

    model_config = ConfigDict(populate_by_name=True)
