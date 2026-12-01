"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: NMR_N01.CLOCK_AND_STATS_WITH_NOTES_ALT
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .NMR_N01_APP_STATS import NMR_N01_APP_STATS
from .NMR_N01_APP_STATUS import NMR_N01_APP_STATUS
from .NMR_N01_CLOCK import NMR_N01_CLOCK

_NMR_N01_APP_STATS = NMR_N01_APP_STATS
_NMR_N01_APP_STATUS = NMR_N01_APP_STATUS
_NMR_N01_CLOCK = NMR_N01_CLOCK


class NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT(HL7Group):
    """HL7 v2 NMR_N01.CLOCK_AND_STATS_WITH_NOTES_ALT group.

    Attributes:
        CLOCK (Optional[NMR_N01_CLOCK]): optional
        APP_STATS (Optional[NMR_N01_APP_STATS]): optional
        APP_STATUS (Optional[NMR_N01_APP_STATUS]): optional
    """

    group_name = 'NMR_N01.CLOCK_AND_STATS_WITH_NOTES_ALT'
    version = '2.6'
    declared_members = (
        Member('CLOCK', _NMR_N01_CLOCK, 1, 0, 1, 'group'),
        Member('APP_STATS', _NMR_N01_APP_STATS, 2, 0, 1, 'group'),
        Member('APP_STATUS', _NMR_N01_APP_STATUS, 3, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CLOCK', _NMR_N01_CLOCK, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 0, 1, member=Member('APP_STATS', _NMR_N01_APP_STATS, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('APP_STATUS', _NMR_N01_APP_STATUS, 3, 0, 1, 'group')),
        )),
    )

    CLOCK: Optional[_NMR_N01_CLOCK] = Field(
        default=None,
        title="CLOCK",
    )

    APP_STATS: Optional[_NMR_N01_APP_STATS] = Field(
        default=None,
        title="APP_STATS",
    )

    APP_STATUS: Optional[_NMR_N01_APP_STATUS] = Field(
        default=None,
        title="APP_STATUS",
    )

    model_config = ConfigDict(populate_by_name=True)
