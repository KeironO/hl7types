"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCM_I21.MEDICATION_ENCODING_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXC import RXC
from ..segments.RXE import RXE
from ..segments.RXR import RXR

from .CCM_I21_MEDICATION_ENCODING_OBSERVATION import CCM_I21_MEDICATION_ENCODING_OBSERVATION

_CCM_I21_MEDICATION_ENCODING_OBSERVATION = CCM_I21_MEDICATION_ENCODING_OBSERVATION
_RXC = RXC
_RXE = RXE
_RXR = RXR


class CCM_I21_MEDICATION_ENCODING_DETAIL(HL7Group):
    """HL7 v2 CCM_I21.MEDICATION_ENCODING_DETAIL group.

    Attributes:
        RXE (RXE): Pharmacy/Treatment Encoded Order, required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
        MEDICATION_ENCODING_OBSERVATION (Optional[List[CCM_I21_MEDICATION_ENCODING_OBSERVATION]]): optional
    """

    group_name = 'CCM_I21.MEDICATION_ENCODING_DETAIL'
    version = '2.8.1'
    declared_members = (
        Member('RXE', _RXE, 1, 1, 1, 'segment'),
        Member('RXR', _RXR, 2, 1, None, 'segment'),
        Member('RXC', _RXC, 3, 0, None, 'segment'),
        Member('MEDICATION_ENCODING_OBSERVATION', _CCM_I21_MEDICATION_ENCODING_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXE', _RXE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXR', _RXR, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('RXC', _RXC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('MEDICATION_ENCODING_OBSERVATION', _CCM_I21_MEDICATION_ENCODING_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    RXE: _RXE = Field(
        title="RXE",
        description="Pharmacy/Treatment Encoded Order",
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

    MEDICATION_ENCODING_OBSERVATION: Optional[List[_CCM_I21_MEDICATION_ENCODING_OBSERVATION]] = Field(
        default=None,
        title="MEDICATION_ENCODING_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
