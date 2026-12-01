"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: VXR_V03.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.RXA import RXA
from ..segments.RXR import RXR

from .VXR_V03_OBSERVATION import VXR_V03_OBSERVATION
from .VXR_V03_TIMING import VXR_V03_TIMING

_ORC = ORC
_RXA = RXA
_RXR = RXR
_VXR_V03_OBSERVATION = VXR_V03_OBSERVATION
_VXR_V03_TIMING = VXR_V03_TIMING


class VXR_V03_ORDER(HL7Group):
    """HL7 v2 VXR_V03.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIMING (Optional[List[VXR_V03_TIMING]]): optional
        RXA (RXA): Pharmacy/Treatment Administration, required
        RXR (Optional[RXR]): Pharmacy/Treatment Route, optional
        OBSERVATION (Optional[List[VXR_V03_OBSERVATION]]): optional
    """

    group_name = 'VXR_V03.ORDER'
    version = '2.5.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIMING', _VXR_V03_TIMING, 2, 0, None, 'group'),
        Member('RXA', _RXA, 3, 1, 1, 'segment'),
        Member('RXR', _RXR, 4, 0, 1, 'segment'),
        Member('OBSERVATION', _VXR_V03_OBSERVATION, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING', _VXR_V03_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 1, 1, member=Member('RXA', _RXA, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('RXR', _RXR, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('OBSERVATION', _VXR_V03_OBSERVATION, 5, 0, None, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIMING: Optional[List[_VXR_V03_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    RXA: _RXA = Field(
        title="RXA",
        description="Pharmacy/Treatment Administration",
    )

    RXR: Optional[_RXR] = Field(
        default=None,
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    OBSERVATION: Optional[List[_VXR_V03_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
