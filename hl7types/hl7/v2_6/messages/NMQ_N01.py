"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: NMQ_N01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.NMQ_N01_CLOCK_AND_STATISTICS import NMQ_N01_CLOCK_AND_STATISTICS
from ..groups.NMQ_N01_QRY_WITH_DETAIL import NMQ_N01_QRY_WITH_DETAIL

_MSH = MSH
_NMQ_N01_CLOCK_AND_STATISTICS = NMQ_N01_CLOCK_AND_STATISTICS
_NMQ_N01_QRY_WITH_DETAIL = NMQ_N01_QRY_WITH_DETAIL
_SFT = SFT
_UAC = UAC


class NMQ_N01(HL7Message):
    """NMQ/NMR - Application management query message (S14.3.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        QRY_WITH_DETAIL (Optional[NMQ_N01_QRY_WITH_DETAIL]): optional
        CLOCK_AND_STATISTICS (List[NMQ_N01_CLOCK_AND_STATISTICS]): required
    """

    structure_id = 'NMQ_N01'
    version = '2.6'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('QRY_WITH_DETAIL', _NMQ_N01_QRY_WITH_DETAIL, 4, 0, 1, 'group'),
        Member('CLOCK_AND_STATISTICS', _NMQ_N01_CLOCK_AND_STATISTICS, 5, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('QRY_WITH_DETAIL', _NMQ_N01_QRY_WITH_DETAIL, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, None, member=Member('CLOCK_AND_STATISTICS', _NMQ_N01_CLOCK_AND_STATISTICS, 5, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SFT: Optional[List[_SFT]] = Field(
        default=None,
        title="SFT",
        description="Software Segment",
    )

    UAC: Optional[_UAC] = Field(
        default=None,
        title="UAC",
        description="User Authentication Credential Segment",
    )

    QRY_WITH_DETAIL: Optional[_NMQ_N01_QRY_WITH_DETAIL] = Field(
        default=None,
        title="QRY_WITH_DETAIL",
    )

    CLOCK_AND_STATISTICS: List[_NMQ_N01_CLOCK_AND_STATISTICS] = Field(
        min_length=1,
        title="CLOCK_AND_STATISTICS",
    )

    model_config = ConfigDict(populate_by_name=True)
