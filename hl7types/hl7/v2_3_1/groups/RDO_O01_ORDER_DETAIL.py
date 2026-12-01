"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RDO_O01.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RXO import RXO
from ..segments.RXR import RXR

from .RDO_O01_COMPONENT import RDO_O01_COMPONENT
from .RDO_O01_OBSERVATION import RDO_O01_OBSERVATION

_NTE = NTE
_RDO_O01_COMPONENT = RDO_O01_COMPONENT
_RDO_O01_OBSERVATION = RDO_O01_OBSERVATION
_RXO = RXO
_RXR = RXR


class RDO_O01_ORDER_DETAIL(HL7Group):
    """HL7 v2 RDO_O01.ORDER_DETAIL group.

    Attributes:
        RXO (RXO): RXO - pharmacy/treatment order segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        RXR (List[RXR]): RXR - pharmacy/treatment route segment, required
        COMPONENT (Optional[RDO_O01_COMPONENT]): optional
        OBSERVATION (Optional[List[RDO_O01_OBSERVATION]]): optional
    """

    group_name = 'RDO_O01.ORDER_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('RXO', _RXO, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('RXR', _RXR, 3, 1, None, 'segment'),
        Member('COMPONENT', _RDO_O01_COMPONENT, 4, 0, 1, 'group'),
        Member('OBSERVATION', _RDO_O01_OBSERVATION, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXO', _RXO, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('RXR', _RXR, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('COMPONENT', _RDO_O01_COMPONENT, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('OBSERVATION', _RDO_O01_OBSERVATION, 5, 0, None, 'group')),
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

    COMPONENT: Optional[_RDO_O01_COMPONENT] = Field(
        default=None,
        title="COMPONENT",
    )

    OBSERVATION: Optional[List[_RDO_O01_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
