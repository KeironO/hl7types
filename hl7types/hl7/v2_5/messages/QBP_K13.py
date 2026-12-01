"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5
Class: QBP_K13
Type: Message
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.QAK import QAK
from ..segments.QPD import QPD

from ..groups.QBP_K13_ROW_DEFINITION import QBP_K13_ROW_DEFINITION

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_QAK = QAK
_QBP_K13_ROW_DEFINITION = QBP_K13_ROW_DEFINITION
_QPD = QPD


class QBP_K13(HL7Message):
    """RTB - Tabular response in response to QBP^Q13 (S3.3.56).

    Attributes:
        MSH (MSH): Message Header, required
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[ERR]): Error, optional
        QAK (QAK): Query Acknowledgment, required
        QPD (QPD): Query Parameter Definition, required
        ROW_DEFINITION (Optional[QBP_K13_ROW_DEFINITION]): optional
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'QBP_K13'
    version = '2.5'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, 1, 'segment'),
        Member('QAK', _QAK, 4, 1, 1, 'segment'),
        Member('QPD', _QPD, 5, 1, 1, 'segment'),
        Member('ROW_DEFINITION', _QBP_K13_ROW_DEFINITION, 6, 0, 1, 'group'),
        Member('DSC', _DSC, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ERR', _ERR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('QAK', _QAK, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('QPD', _QPD, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('ROW_DEFINITION', _QBP_K13_ROW_DEFINITION, 6, 0, 1, 'group')),
            Particle('member', (1, 7), 0, 1, member=Member('DSC', _DSC, 7, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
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

    ROW_DEFINITION: Optional[_QBP_K13_ROW_DEFINITION] = Field(
        default=None,
        title="ROW_DEFINITION",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
