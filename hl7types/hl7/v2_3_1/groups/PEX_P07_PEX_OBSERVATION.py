"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PEX_P07.PEX_OBSERVATION
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PEO import PEO

from .PEX_P07_PEX_CAUSE import PEX_P07_PEX_CAUSE

_PEO = PEO
_PEX_P07_PEX_CAUSE = PEX_P07_PEX_CAUSE


class PEX_P07_PEX_OBSERVATION(HL7Group):
    """HL7 v2 PEX_P07.PEX_OBSERVATION group.

    Attributes:
        PEO (PEO): PEO - product experience observation segment, required
        PEX_CAUSE (List[PEX_P07_PEX_CAUSE]): required
    """

    group_name = 'PEX_P07.PEX_OBSERVATION'
    version = '2.3.1'
    declared_members = (
        Member('PEO', _PEO, 1, 1, 1, 'segment'),
        Member('PEX_CAUSE', _PEX_P07_PEX_CAUSE, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PEO', _PEO, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PEX_CAUSE', _PEX_P07_PEX_CAUSE, 2, 1, None, 'group')),
        )),
    )

    PEO: _PEO = Field(
        title="PEO",
        description="PEO - product experience observation segment",
    )

    PEX_CAUSE: List[_PEX_P07_PEX_CAUSE] = Field(
        min_length=1,
        title="PEX_CAUSE",
    )

    model_config = ConfigDict(populate_by_name=True)
