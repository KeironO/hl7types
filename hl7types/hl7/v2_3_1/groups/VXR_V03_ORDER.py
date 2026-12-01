"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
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

_ORC = ORC
_RXA = RXA
_RXR = RXR
_VXR_V03_OBSERVATION = VXR_V03_OBSERVATION


class VXR_V03_ORDER(HL7Group):
    """HL7 v2 VXR_V03.ORDER group.

    Attributes:
        ORC (Optional[ORC]): ORC - common order segment, optional
        RXA (RXA): RXA - pharmacy/treatment administration segment, required
        RXR (Optional[RXR]): RXR - pharmacy/treatment route segment, optional
        OBSERVATION (Optional[List[VXR_V03_OBSERVATION]]): optional
    """

    group_name = 'VXR_V03.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 0, 1, 'segment'),
        Member('RXA', _RXA, 2, 1, 1, 'segment'),
        Member('RXR', _RXR, 3, 0, 1, 'segment'),
        Member('OBSERVATION', _VXR_V03_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('ORC', _ORC, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RXA', _RXA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('RXR', _RXR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('OBSERVATION', _VXR_V03_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="ORC - common order segment",
    )

    RXA: _RXA = Field(
        title="RXA",
        description="RXA - pharmacy/treatment administration segment",
    )

    RXR: Optional[_RXR] = Field(
        default=None,
        title="RXR",
        description="RXR - pharmacy/treatment route segment",
    )

    OBSERVATION: Optional[List[_VXR_V03_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
