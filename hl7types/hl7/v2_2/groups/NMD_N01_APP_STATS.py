"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: NMD_N01.APP_STATS
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NST import NST
from ..segments.NTE import NTE

_NST = NST
_NTE = NTE


class NMD_N01_APP_STATS(HL7Group):
    """HL7 v2 NMD_N01.APP_STATS group.

    Attributes:
        NST (NST): Statistics, required
        NTE (Optional[List[NTE]]): NOTES AND COMMENTS, optional
    """

    group_name = 'NMD_N01.APP_STATS'
    version = '2.2'
    declared_members = (
        Member('NST', _NST, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('NST', _NST, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    NST: _NST = Field(
        title="NST",
        description="Statistics",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NOTES AND COMMENTS",
    )

    model_config = ConfigDict(populate_by_name=True)
