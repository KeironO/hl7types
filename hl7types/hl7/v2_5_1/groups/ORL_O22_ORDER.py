"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORL_O22.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .ORL_O22_OBSERVATION_REQUEST import ORL_O22_OBSERVATION_REQUEST
from .ORL_O22_TIMING import ORL_O22_TIMING

_ORC = ORC
_ORL_O22_OBSERVATION_REQUEST = ORL_O22_OBSERVATION_REQUEST
_ORL_O22_TIMING = ORL_O22_TIMING


class ORL_O22_ORDER(HL7Group):
    """HL7 v2 ORL_O22.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIMING (Optional[List[ORL_O22_TIMING]]): optional
        OBSERVATION_REQUEST (Optional[ORL_O22_OBSERVATION_REQUEST]): optional
    """

    group_name = 'ORL_O22.ORDER'
    version = '2.5.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIMING', _ORL_O22_TIMING, 2, 0, None, 'group'),
        Member('OBSERVATION_REQUEST', _ORL_O22_OBSERVATION_REQUEST, 3, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING', _ORL_O22_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('OBSERVATION_REQUEST', _ORL_O22_OBSERVATION_REQUEST, 3, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIMING: Optional[List[_ORL_O22_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    OBSERVATION_REQUEST: Optional[_ORL_O22_OBSERVATION_REQUEST] = Field(
        default=None,
        title="OBSERVATION_REQUEST",
    )

    model_config = ConfigDict(populate_by_name=True)
