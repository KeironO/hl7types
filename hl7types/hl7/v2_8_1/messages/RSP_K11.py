"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_K11
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.QAK import QAK
from ..segments.QPD import QPD
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.RSP_K11_SEGMENT_PATTERN import RSP_K11_SEGMENT_PATTERN

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_QAK = QAK
_QPD = QPD
_RSP_K11_SEGMENT_PATTERN = RSP_K11_SEGMENT_PATTERN
_SFT = SFT
_UAC = UAC


class RSP_K11(HL7Message):
    """RSP - Segment pattern response in response to QBP^Q11 (S15.3.7).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[ERR]): Error, optional
        QAK (QAK): Query Acknowledgment, required
        QPD (QPD): Query Parameter Definition, required
        SEGMENT_PATTERN (Optional[RSP_K11_SEGMENT_PATTERN]): optional
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'RSP_K11'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('MSA', _MSA, 4, 1, 1, 'segment'),
        Member('ERR', _ERR, 5, 0, 1, 'segment'),
        Member('QAK', _QAK, 6, 1, 1, 'segment'),
        Member('QPD', _QPD, 7, 1, 1, 'segment'),
        Member('SEGMENT_PATTERN', _RSP_K11_SEGMENT_PATTERN, 8, 0, 1, 'group'),
        Member('DSC', _DSC, 9, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('MSA', _MSA, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('ERR', _ERR, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('QAK', _QAK, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 1, 1, member=Member('QPD', _QPD, 7, 1, 1, 'segment')),
            Particle('member', (1, 8), 0, 1, member=Member('SEGMENT_PATTERN', _RSP_K11_SEGMENT_PATTERN, 8, 0, 1, 'group')),
            Particle('member', (1, 9), 0, 1, member=Member('DSC', _DSC, 9, 0, 1, 'segment')),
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

    MSA: _MSA = Field(
        title="MSA",
        description="Message Acknowledgment",
    )

    ERR: Optional[_ERR] = Field(
        default=None,
        title="ERR",
        description="Error",
    )

    QAK: _QAK = Field(
        title="QAK",
        description="Query Acknowledgment",
    )

    QPD: _QPD = Field(
        title="QPD",
        description="Query Parameter Definition",
    )

    SEGMENT_PATTERN: Optional[_RSP_K11_SEGMENT_PATTERN] = Field(
        default=None,
        title="SEGMENT_PATTERN",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
