"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: QBP_Qnn
Type: Message
"""
from __future__ import annotations

from typing import Optional, List, Any
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.QAK import QAK
from ..segments.QPD import QPD
from ..segments.RCP import RCP
from ..segments.RDF import RDF
from ..segments.SFT import SFT
from ..segments.UAC import UAC

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_QAK = QAK
_QPD = QPD
_RCP = RCP
_RDF = RDF
_SFT = SFT
_UAC = UAC


class QBP_Qnn(HL7Message):
    """HL7 v2 QBP_Qnn message.

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        QPD (QPD): Query Parameter Definition, required
        RDF (Optional[RDF]): Table Row Definition, optional
        RCP (RCP): Response Control Parameter, required
        DSC (Optional[DSC]): Continuation Pointer, optional
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[ERR]): Error, optional
        QAK (QAK): Query Acknowledgment, required
        anyhl7segment (Any): required
    """

    structure_id = 'QBP_Qnn'
    version = '2.6'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('QPD', _QPD, 4, 1, 1, 'segment'),
        Member('RDF', _RDF, 5, 0, 1, 'segment'),
        Member('RCP', _RCP, 6, 1, 1, 'segment'),
        Member('DSC', _DSC, 7, 0, 1, 'segment'),
        Member('MSA', _MSA, 8, 1, 1, 'segment'),
        Member('ERR', _ERR, 9, 0, 1, 'segment'),
        Member('QAK', _QAK, 10, 1, 1, 'segment'),
        Member('anyhl7segment', None, 11, 1, 1, 'wildcard'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('QPD', _QPD, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('RDF', _RDF, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('RCP', _RCP, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('DSC', _DSC, 7, 0, 1, 'segment')),
            Particle('member', (1, 8), 1, 1, member=Member('MSH', _MSH, 8, 1, 1, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('SFT', _SFT, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, 1, member=Member('UAC', _UAC, 10, 0, 1, 'segment')),
            Particle('member', (1, 11), 1, 1, member=Member('MSA', _MSA, 11, 1, 1, 'segment')),
            Particle('member', (1, 12), 0, 1, member=Member('ERR', _ERR, 12, 0, 1, 'segment')),
            Particle('member', (1, 13), 1, 1, member=Member('QAK', _QAK, 13, 1, 1, 'segment')),
            Particle('member', (1, 14), 1, 1, member=Member('QPD', _QPD, 14, 1, 1, 'segment')),
            Particle('member', (1, 15), 1, 1, member=Member('anyhl7segment', None, 15, 1, 1, 'wildcard')),
            Particle('member', (1, 16), 0, 1, member=Member('DSC', _DSC, 16, 0, 1, 'segment')),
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

    QPD: _QPD = Field(
        title="QPD",
        description="Query Parameter Definition",
    )

    RDF: Optional[_RDF] = Field(
        default=None,
        title="RDF",
        description="Table Row Definition",
    )

    RCP: _RCP = Field(
        title="RCP",
        description="Response Control Parameter",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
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

    anyhl7segment: Any

    model_config = ConfigDict(populate_by_name=True)
