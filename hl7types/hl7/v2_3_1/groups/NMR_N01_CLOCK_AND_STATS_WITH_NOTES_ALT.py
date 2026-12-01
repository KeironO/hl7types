"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: NMR_N01.CLOCK_AND_STATS_WITH_NOTES_ALT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NCK import NCK
from ..segments.NSC import NSC
from ..segments.NST import NST
from ..segments.NTE import NTE

_NCK = NCK
_NSC = NSC
_NST = NST
_NTE = NTE


class NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT(HL7Group):
    """HL7 v2 NMR_N01.CLOCK_AND_STATS_WITH_NOTES_ALT group.

    Attributes:
        NCK (Optional[NCK]): System Clock, optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        NST (Optional[NST]): Application control level statistics, optional
        NSC (Optional[NSC]): Application status change, optional
    """

    group_name = 'NMR_N01.CLOCK_AND_STATS_WITH_NOTES_ALT'
    version = '2.3.1'
    declared_members = (
        Member('NCK', _NCK, 1, 0, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('NST', _NST, 3, 0, 1, 'segment'),
        Member('NSC', _NSC, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('NCK', _NCK, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('NST', _NST, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('NSC', _NSC, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
        )),
    )

    NCK: Optional[_NCK] = Field(
        default=None,
        title="NCK",
        description="System Clock",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    NST: Optional[_NST] = Field(
        default=None,
        title="NST",
        description="Application control level statistics",
    )

    NSC: Optional[_NSC] = Field(
        default=None,
        title="NSC",
        description="Application status change",
    )

    model_config = ConfigDict(populate_by_name=True)
