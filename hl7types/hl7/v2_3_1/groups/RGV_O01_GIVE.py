"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RGV_O01.GIVE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXC import RXC
from ..segments.RXG import RXG
from ..segments.RXR import RXR

from .RGV_O01_OBSERVATION import RGV_O01_OBSERVATION

_RGV_O01_OBSERVATION = RGV_O01_OBSERVATION
_RXC = RXC
_RXG = RXG
_RXR = RXR


class RGV_O01_GIVE(HL7Group):
    """HL7 v2 RGV_O01.GIVE group.

    Attributes:
        RXG (RXG): RXG - pharmacy/treatment give segment, required
        RXR (List[RXR]): RXR - pharmacy/treatment route segment, required
        RXC (Optional[List[RXC]]): RXC - pharmacy/treatment component order segment, optional
        OBSERVATION (List[RGV_O01_OBSERVATION]): required
    """

    group_name = 'RGV_O01.GIVE'
    version = '2.3.1'
    declared_members = (
        Member('RXG', _RXG, 1, 1, 1, 'segment'),
        Member('RXR', _RXR, 2, 1, None, 'segment'),
        Member('RXC', _RXC, 3, 0, None, 'segment'),
        Member('OBSERVATION', _RGV_O01_OBSERVATION, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXG', _RXG, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXR', _RXR, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('RXC', _RXC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('OBSERVATION', _RGV_O01_OBSERVATION, 4, 1, None, 'group')),
        )),
    )

    RXG: _RXG = Field(
        title="RXG",
        description="RXG - pharmacy/treatment give segment",
    )

    RXR: List[_RXR] = Field(
        min_length=1,
        title="RXR",
        description="RXR - pharmacy/treatment route segment",
    )

    RXC: Optional[List[_RXC]] = Field(
        default=None,
        title="RXC",
        description="RXC - pharmacy/treatment component order segment",
    )

    OBSERVATION: List[_RGV_O01_OBSERVATION] = Field(
        min_length=1,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
