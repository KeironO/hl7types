"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RRA_O18.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .RRA_O18_ADMINISTRATION import RRA_O18_ADMINISTRATION
from .RRA_O18_TIMING import RRA_O18_TIMING

_ORC = ORC
_PRT = PRT
_RRA_O18_ADMINISTRATION = RRA_O18_ADMINISTRATION
_RRA_O18_TIMING = RRA_O18_TIMING


class RRA_O18_ORDER(HL7Group):
    """HL7 v2 RRA_O18.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[RRA_O18_TIMING]]): optional
        ADMINISTRATION (Optional[RRA_O18_ADMINISTRATION]): optional
    """

    group_name = 'RRA_O18.ORDER'
    version = '2.7.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _RRA_O18_TIMING, 3, 0, None, 'group'),
        Member('ADMINISTRATION', _RRA_O18_ADMINISTRATION, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _RRA_O18_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ADMINISTRATION', _RRA_O18_ADMINISTRATION, 4, 0, 1, 'group')),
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

    TIMING: Optional[List[_RRA_O18_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ADMINISTRATION: Optional[_RRA_O18_ADMINISTRATION] = Field(
        default=None,
        title="ADMINISTRATION",
    )

    model_config = ConfigDict(populate_by_name=True)
