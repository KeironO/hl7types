"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RRG_O16.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .RRG_O16_GIVE import RRG_O16_GIVE
from .RRG_O16_TIMING import RRG_O16_TIMING

_ORC = ORC
_PRT = PRT
_RRG_O16_GIVE = RRG_O16_GIVE
_RRG_O16_TIMING = RRG_O16_TIMING


class RRG_O16_ORDER(HL7Group):
    """HL7 v2 RRG_O16.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[RRG_O16_TIMING]]): optional
        GIVE (Optional[RRG_O16_GIVE]): optional
    """

    group_name = 'RRG_O16.ORDER'
    version = '2.7.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _RRG_O16_TIMING, 3, 0, None, 'group'),
        Member('GIVE', _RRG_O16_GIVE, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _RRG_O16_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('GIVE', _RRG_O16_GIVE, 4, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    TIMING: Optional[List[_RRG_O16_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    GIVE: Optional[_RRG_O16_GIVE] = Field(
        default=None,
        title="GIVE",
    )

    model_config = ConfigDict(populate_by_name=True)
