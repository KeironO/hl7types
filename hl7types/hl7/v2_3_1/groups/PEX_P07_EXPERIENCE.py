"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PEX_P07.EXPERIENCE
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PES import PES

from .PEX_P07_PEX_OBSERVATION import PEX_P07_PEX_OBSERVATION

_PES = PES
_PEX_P07_PEX_OBSERVATION = PEX_P07_PEX_OBSERVATION


class PEX_P07_EXPERIENCE(HL7Group):
    """HL7 v2 PEX_P07.EXPERIENCE group.

    Attributes:
        PES (PES): PES - product experience sender segment, required
        PEX_OBSERVATION (List[PEX_P07_PEX_OBSERVATION]): required
    """

    group_name = 'PEX_P07.EXPERIENCE'
    version = '2.3.1'
    declared_members = (
        Member('PES', _PES, 1, 1, 1, 'segment'),
        Member('PEX_OBSERVATION', _PEX_P07_PEX_OBSERVATION, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PES', _PES, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PEX_OBSERVATION', _PEX_P07_PEX_OBSERVATION, 2, 1, None, 'group')),
        )),
    )

    PES: _PES = Field(
        title="PES",
        description="PES - product experience sender segment",
    )

    PEX_OBSERVATION: List[_PEX_P07_PEX_OBSERVATION] = Field(
        min_length=1,
        title="PEX_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
