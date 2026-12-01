"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: TBR_R08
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
from ..segments.RDF import RDF
from ..segments.RDT import RDT
from ..segments.SFT import SFT

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_QAK = QAK
_RDF = RDF
_RDT = RDT
_SFT = SFT


class TBR_R08(HL7Message):
    """HL7 v2 TBR_R08 message.

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[ERR]): Error, optional
        QAK (QAK): Query Acknowledgment, required
        RDF (RDF): Table Row Definition, required
        RDT (List[RDT]): Table Row Data, required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'TBR_R08'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('MSA', _MSA, 3, 1, 1, 'segment'),
        Member('ERR', _ERR, 4, 0, 1, 'segment'),
        Member('QAK', _QAK, 5, 1, 1, 'segment'),
        Member('RDF', _RDF, 6, 1, 1, 'segment'),
        Member('RDT', _RDT, 7, 1, None, 'segment'),
        Member('DSC', _DSC, 8, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('MSA', _MSA, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('ERR', _ERR, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('QAK', _QAK, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('RDF', _RDF, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 1, None, member=Member('RDT', _RDT, 7, 1, None, 'segment')),
            Particle('member', (1, 8), 0, 1, member=Member('DSC', _DSC, 8, 0, 1, 'segment')),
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

    QAK: _QAK = Field(
        title="QAK",
        description="Query Acknowledgment",
    )

    RDF: _RDF = Field(
        title="RDF",
        description="Table Row Definition",
    )

    RDT: List[_RDT] = Field(
        min_length=1,
        title="RDT",
        description="Table Row Data",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
