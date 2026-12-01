"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: NMR_N02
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

from ..groups.NMR_N02_CLOCK_AND_STATS_WITH_NOTES_ALT import NMR_N02_CLOCK_AND_STATS_WITH_NOTES_ALT

_ERR = ERR
_MSA = MSA
_MSH = MSH
_NMR_N02_CLOCK_AND_STATS_WITH_NOTES_ALT = NMR_N02_CLOCK_AND_STATS_WITH_NOTES_ALT
_QRD = QRD


class NMR_N02(HL7Message):
    """HL7 v2 NMR_N02 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        MSA (MSA): MESSAGE ACKNOWLEDGMENT, required
        ERR (Optional[ERR]): ERROR, optional
        QRD (Optional[QRD]): QUERY DEFINITION, optional
        CLOCK_AND_STATS_WITH_NOTES_ALT (List[NMR_N02_CLOCK_AND_STATS_WITH_NOTES_ALT]): required
    """

    structure_id = 'NMR_N02'
    version = '2.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, 1, 'segment'),
        Member('QRD', _QRD, 4, 0, 1, 'segment'),
        Member('CLOCK_AND_STATS_WITH_NOTES_ALT', _NMR_N02_CLOCK_AND_STATS_WITH_NOTES_ALT, 5, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ERR', _ERR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('QRD', _QRD, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('CLOCK_AND_STATS_WITH_NOTES_ALT', _NMR_N02_CLOCK_AND_STATS_WITH_NOTES_ALT, 5, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MESSAGE HEADER",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="MESSAGE ACKNOWLEDGMENT",
    )

    ERR: Optional[_ERR] = Field(
        default=None,
        title="ERR",
        description="ERROR",
    )

    QRD: Optional[_QRD] = Field(
        default=None,
        title="QRD",
        description="QUERY DEFINITION",
    )

    CLOCK_AND_STATS_WITH_NOTES_ALT: List[_NMR_N02_CLOCK_AND_STATS_WITH_NOTES_ALT] = Field(
        min_length=1,
        title="CLOCK_AND_STATS_WITH_NOTES_ALT",
    )

    model_config = ConfigDict(populate_by_name=True)
