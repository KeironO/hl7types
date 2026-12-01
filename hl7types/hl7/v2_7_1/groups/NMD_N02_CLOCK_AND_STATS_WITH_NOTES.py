"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: NMD_N02.CLOCK_AND_STATS_WITH_NOTES
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .NMD_N02_APP_STATS import NMD_N02_APP_STATS
from .NMD_N02_APP_STATUS import NMD_N02_APP_STATUS
from .NMD_N02_CLOCK import NMD_N02_CLOCK

_NMD_N02_APP_STATS = NMD_N02_APP_STATS
_NMD_N02_APP_STATUS = NMD_N02_APP_STATUS
_NMD_N02_CLOCK = NMD_N02_CLOCK


class NMD_N02_CLOCK_AND_STATS_WITH_NOTES(HL7Group):
    """HL7 v2 NMD_N02.CLOCK_AND_STATS_WITH_NOTES group.

    Attributes:
        CLOCK (Optional[NMD_N02_CLOCK]): optional
        APP_STATS (Optional[NMD_N02_APP_STATS]): optional
        APP_STATUS (Optional[NMD_N02_APP_STATUS]): optional
    """

    group_name = 'NMD_N02.CLOCK_AND_STATS_WITH_NOTES'
    version = '2.7.1'
    declared_members = (
        Member('CLOCK', _NMD_N02_CLOCK, 1, 0, 1, 'group'),
        Member('APP_STATS', _NMD_N02_APP_STATS, 2, 0, 1, 'group'),
        Member('APP_STATUS', _NMD_N02_APP_STATUS, 3, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CLOCK', _NMD_N02_CLOCK, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 0, 1, member=Member('APP_STATS', _NMD_N02_APP_STATS, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('APP_STATUS', _NMD_N02_APP_STATUS, 3, 0, 1, 'group')),
        )),
    )

    CLOCK: Optional[_NMD_N02_CLOCK] = Field(
        default=None,
        title="CLOCK",
    )

    APP_STATS: Optional[_NMD_N02_APP_STATS] = Field(
        default=None,
        title="APP_STATS",
    )

    APP_STATUS: Optional[_NMD_N02_APP_STATUS] = Field(
        default=None,
        title="APP_STATUS",
    )

    model_config = ConfigDict(populate_by_name=True)
