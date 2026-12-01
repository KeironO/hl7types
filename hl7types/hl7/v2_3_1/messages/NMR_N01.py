"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: NMR_N01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.QRD import QRD

from ..groups.NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT import NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT

_ERR = ERR
_MSA = MSA
_MSH = MSH
_NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT = NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT
_QRD = QRD


class NMR_N01(HL7Message):
    """NMQ/NMR - Application management query message.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        MSA (MSA): MSA - message acknowledgment segment, required
        ERR (Optional[List[ERR]]): ERR - error segment, optional
        QRD (Optional[QRD]): QRD - original-style query definition segment, optional
        CLOCK_AND_STATS_WITH_NOTES_ALT (List[NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT]): required
    """

    structure_id = 'NMR_N01'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, None, 'segment'),
        Member('QRD', _QRD, 4, 0, 1, 'segment'),
        Member('CLOCK_AND_STATS_WITH_NOTES_ALT', _NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT, 5, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ERR', _ERR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('QRD', _QRD, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('CLOCK_AND_STATS_WITH_NOTES_ALT', _NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT, 5, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="MSA - message acknowledgment segment",
    )

    ERR: Optional[List[_ERR]] = Field(
        default=None,
        title="ERR",
        description="ERR - error segment",
    )

    QRD: Optional[_QRD] = Field(
        default=None,
        title="QRD",
        description="QRD - original-style query definition segment",
    )

    CLOCK_AND_STATS_WITH_NOTES_ALT: List[_NMR_N01_CLOCK_AND_STATS_WITH_NOTES_ALT] = Field(
        min_length=1,
        title="CLOCK_AND_STATS_WITH_NOTES_ALT",
    )

    model_config = ConfigDict(populate_by_name=True)
