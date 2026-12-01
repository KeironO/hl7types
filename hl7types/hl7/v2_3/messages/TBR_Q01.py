"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: TBR_Q01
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

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_QAK = QAK
_RDF = RDF
_RDT = RDT


class TBR_Q01(HL7Message):
    """QRY/DSR - Query sent for immediate response.

    Attributes:
        MSH (MSH): Message header segment, required
        MSA (MSA): Message acknowledgement segment, required
        ERR (Optional[ERR]): Error segment, optional
        QAK (QAK): Query Acknowledgement, required
        RDF (RDF): Table Row Definition, required
        RDT (List[RDT]): Table Row Data, required
        DSC (Optional[DSC]): Continuation pointer segment, optional
    """

    structure_id = 'TBR_Q01'
    version = '2.3'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, 1, 'segment'),
        Member('QAK', _QAK, 4, 1, 1, 'segment'),
        Member('RDF', _RDF, 5, 1, 1, 'segment'),
        Member('RDT', _RDT, 6, 1, None, 'segment'),
        Member('DSC', _DSC, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ERR', _ERR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('QAK', _QAK, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('RDF', _RDF, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('RDT', _RDT, 6, 1, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('DSC', _DSC, 7, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message header segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="Message acknowledgement segment",
    )

    ERR: Optional[_ERR] = Field(
        default=None,
        title="ERR",
        description="Error segment",
    )

    QAK: _QAK = Field(
        title="QAK",
        description="Query Acknowledgement",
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
        description="Continuation pointer segment",
    )

    model_config = ConfigDict(populate_by_name=True)
