"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: QCK_Q02
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.QAK import QAK
from ..segments.SFT import SFT

_ERR = ERR
_MSA = MSA
_MSH = MSH
_QAK = QAK
_SFT = SFT


class QCK_Q02(HL7Message):
    """HL7 v2 QCK_Q02 message.

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[ERR]): Error, optional
        QAK (Optional[QAK]): Query Acknowledgment, optional
    """

    structure_id = 'QCK_Q02'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('MSA', _MSA, 3, 1, 1, 'segment'),
        Member('ERR', _ERR, 4, 0, 1, 'segment'),
        Member('QAK', _QAK, 5, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('MSA', _MSA, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('ERR', _ERR, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('QAK', _QAK, 5, 0, 1, 'segment')),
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

    MSA: _MSA = Field(
        title="MSA",
        description="Message Acknowledgment",
    )

    ERR: Optional[_ERR] = Field(
        default=None,
        title="ERR",
        description="Error",
    )

    QAK: Optional[_QAK] = Field(
        default=None,
        title="QAK",
        description="Query Acknowledgment",
    )

    model_config = ConfigDict(populate_by_name=True)
