"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RAS_O17.ADMINISTRATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRT import PRT
from ..segments.RXA import RXA
from ..segments.RXR import RXR

from .RAS_O17_OBSERVATION import RAS_O17_OBSERVATION

_PRT = PRT
_RAS_O17_OBSERVATION = RAS_O17_OBSERVATION
_RXA = RXA
_RXR = RXR


class RAS_O17_ADMINISTRATION(HL7Group):
    """HL7 v2 RAS_O17.ADMINISTRATION group.

    Attributes:
        RXA (List[RXA]): Pharmacy/Treatment Administration, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        RXR (RXR): Pharmacy/Treatment Route, required
        OBSERVATION (Optional[List[RAS_O17_OBSERVATION]]): optional
    """

    group_name = 'RAS_O17.ADMINISTRATION'
    version = '2.8.1'
    declared_members = (
        Member('RXA', _RXA, 1, 1, None, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('RXR', _RXR, 3, 1, 1, 'segment'),
        Member('OBSERVATION', _RAS_O17_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('RXA', _RXA, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('RXR', _RXR, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('OBSERVATION', _RAS_O17_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    RXA: List[_RXA] = Field(
        min_length=1,
        title="RXA",
        description="Pharmacy/Treatment Administration",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    RXR: _RXR = Field(
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    OBSERVATION: Optional[List[_RAS_O17_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
