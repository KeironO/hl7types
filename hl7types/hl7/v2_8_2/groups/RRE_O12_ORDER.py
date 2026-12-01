"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RRE_O12.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .RRE_O12_ENCODING import RRE_O12_ENCODING
from .RRE_O12_TIMING import RRE_O12_TIMING

_ORC = ORC
_PRT = PRT
_RRE_O12_ENCODING = RRE_O12_ENCODING
_RRE_O12_TIMING = RRE_O12_TIMING


class RRE_O12_ORDER(HL7Group):
    """HL7 v2 RRE_O12.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[RRE_O12_TIMING]]): optional
        ENCODING (Optional[RRE_O12_ENCODING]): optional
    """

    group_name = 'RRE_O12.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _RRE_O12_TIMING, 3, 0, None, 'group'),
        Member('ENCODING', _RRE_O12_ENCODING, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _RRE_O12_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ENCODING', _RRE_O12_ENCODING, 4, 0, 1, 'group')),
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

    TIMING: Optional[List[_RRE_O12_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ENCODING: Optional[_RRE_O12_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    model_config = ConfigDict(populate_by_name=True)
