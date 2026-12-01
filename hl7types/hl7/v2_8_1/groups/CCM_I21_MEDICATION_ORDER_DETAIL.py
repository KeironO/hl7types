"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCM_I21.MEDICATION_ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXC import RXC
from ..segments.RXO import RXO
from ..segments.RXR import RXR

from .CCM_I21_MEDICATION_ORDER_OBSERVATION import CCM_I21_MEDICATION_ORDER_OBSERVATION

_CCM_I21_MEDICATION_ORDER_OBSERVATION = CCM_I21_MEDICATION_ORDER_OBSERVATION
_RXC = RXC
_RXO = RXO
_RXR = RXR


class CCM_I21_MEDICATION_ORDER_DETAIL(HL7Group):
    """HL7 v2 CCM_I21.MEDICATION_ORDER_DETAIL group.

    Attributes:
        RXO (RXO): Pharmacy/Treatment Order, required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
        MEDICATION_ORDER_OBSERVATION (Optional[List[CCM_I21_MEDICATION_ORDER_OBSERVATION]]): optional
    """

    group_name = 'CCM_I21.MEDICATION_ORDER_DETAIL'
    version = '2.8.1'
    declared_members = (
        Member('RXO', _RXO, 1, 1, 1, 'segment'),
        Member('RXR', _RXR, 2, 1, None, 'segment'),
        Member('RXC', _RXC, 3, 0, None, 'segment'),
        Member('MEDICATION_ORDER_OBSERVATION', _CCM_I21_MEDICATION_ORDER_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXO', _RXO, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXR', _RXR, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('RXC', _RXC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('MEDICATION_ORDER_OBSERVATION', _CCM_I21_MEDICATION_ORDER_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    RXO: _RXO = Field(
        title="RXO",
        description="Pharmacy/Treatment Order",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    RXC: Optional[List[_RXC]] = Field(
        default=None,
        title="RXC",
        description="Pharmacy/Treatment Component Order",
    )

    MEDICATION_ORDER_OBSERVATION: Optional[List[_CCM_I21_MEDICATION_ORDER_OBSERVATION]] = Field(
        default=None,
        title="MEDICATION_ORDER_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
