"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RGV_O15.GIVE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CDO import CDO
from ..segments.RXC import RXC
from ..segments.RXG import RXG
from ..segments.RXR import RXR

from .RGV_O15_OBSERVATION import RGV_O15_OBSERVATION
from .RGV_O15_TIMING_GIVE import RGV_O15_TIMING_GIVE

_CDO = CDO
_RGV_O15_OBSERVATION = RGV_O15_OBSERVATION
_RGV_O15_TIMING_GIVE = RGV_O15_TIMING_GIVE
_RXC = RXC
_RXG = RXG
_RXR = RXR


class RGV_O15_GIVE(HL7Group):
    """HL7 v2 RGV_O15.GIVE group.

    Attributes:
        RXG (RXG): Pharmacy/Treatment Give, required
        TIMING_GIVE (List[RGV_O15_TIMING_GIVE]): required
        RXR (List[RXR]): Pharmacy/Treatment Route, required
        RXC (Optional[List[RXC]]): Pharmacy/Treatment Component Order, optional
        CDO (Optional[List[CDO]]): Cumulative Dosage, optional
        OBSERVATION (Optional[List[RGV_O15_OBSERVATION]]): optional
    """

    group_name = 'RGV_O15.GIVE'
    version = '2.8.1'
    declared_members = (
        Member('RXG', _RXG, 1, 1, 1, 'segment'),
        Member('TIMING_GIVE', _RGV_O15_TIMING_GIVE, 2, 1, None, 'group'),
        Member('RXR', _RXR, 3, 1, None, 'segment'),
        Member('RXC', _RXC, 4, 0, None, 'segment'),
        Member('CDO', _CDO, 5, 0, None, 'segment'),
        Member('OBSERVATION', _RGV_O15_OBSERVATION, 6, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXG', _RXG, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('TIMING_GIVE', _RGV_O15_TIMING_GIVE, 2, 1, None, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('RXR', _RXR, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('RXC', _RXC, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('CDO', _CDO, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('OBSERVATION', _RGV_O15_OBSERVATION, 6, 0, None, 'group')),
        )),
    )

    RXG: _RXG = Field(
        title="RXG",
        description="Pharmacy/Treatment Give",
    )

    TIMING_GIVE: List[_RGV_O15_TIMING_GIVE] = Field(
        min_length=1,
        title="TIMING_GIVE",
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

    CDO: Optional[List[_CDO]] = Field(
        default=None,
        title="CDO",
        description="Cumulative Dosage",
    )

    OBSERVATION: Optional[List[_RGV_O15_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
