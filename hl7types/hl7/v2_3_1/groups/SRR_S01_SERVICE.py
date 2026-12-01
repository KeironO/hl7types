"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SRR_S01.SERVICE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AIS import AIS
from ..segments.NTE import NTE

_AIS = AIS
_NTE = NTE


class SRR_S01_SERVICE(HL7Group):
    """HL7 v2 SRR_S01.SERVICE group.

    Attributes:
        AIS (AIS): AIS - appointment information - service segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    group_name = 'SRR_S01.SERVICE'
    version = '2.3.1'
    declared_members = (
        Member('AIS', _AIS, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('AIS', _AIS, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    AIS: _AIS = Field(
        title="AIS",
        description="AIS - appointment information - service segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
