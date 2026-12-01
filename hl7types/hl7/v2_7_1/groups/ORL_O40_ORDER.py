"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: ORL_O40.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .ORL_O40_OBSERVATION_REQUEST import ORL_O40_OBSERVATION_REQUEST
from .ORL_O40_TIMING import ORL_O40_TIMING

_ORC = ORC
_ORL_O40_OBSERVATION_REQUEST = ORL_O40_OBSERVATION_REQUEST
_ORL_O40_TIMING = ORL_O40_TIMING
_PRT = PRT


class ORL_O40_ORDER(HL7Group):
    """HL7 v2 ORL_O40.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[ORL_O40_TIMING]]): optional
        OBSERVATION_REQUEST (Optional[ORL_O40_OBSERVATION_REQUEST]): optional
    """

    group_name = 'ORL_O40.ORDER'
    version = '2.7.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _ORL_O40_TIMING, 3, 0, None, 'group'),
        Member('OBSERVATION_REQUEST', _ORL_O40_OBSERVATION_REQUEST, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _ORL_O40_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('OBSERVATION_REQUEST', _ORL_O40_OBSERVATION_REQUEST, 4, 0, 1, 'group')),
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

    TIMING: Optional[List[_ORL_O40_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    OBSERVATION_REQUEST: Optional[_ORL_O40_OBSERVATION_REQUEST] = Field(
        default=None,
        title="OBSERVATION_REQUEST",
    )

    model_config = ConfigDict(populate_by_name=True)
