"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: PTR_PCF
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
from ..segments.QRD import QRD
from ..segments.SFT import SFT

from ..groups.PTR_PCF_PATIENT import PTR_PCF_PATIENT

_ERR = ERR
_MSA = MSA
_MSH = MSH
_PTR_PCF_PATIENT = PTR_PCF_PATIENT
_QAK = QAK
_QRD = QRD
_SFT = SFT


class PTR_PCF(HL7Message):
    """PTR - PC/ pathway (problem-oriented) query response (S12.3.10).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[List[ERR]]): Error, optional
        QAK (Optional[QAK]): Query Acknowledgment, optional
        QRD (QRD): Original-Style Query Definition, required
        PATIENT (List[PTR_PCF_PATIENT]): required
    """

    structure_id = 'PTR_PCF'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('MSA', _MSA, 3, 1, 1, 'segment'),
        Member('ERR', _ERR, 4, 0, None, 'segment'),
        Member('QAK', _QAK, 5, 0, 1, 'segment'),
        Member('QRD', _QRD, 6, 1, 1, 'segment'),
        Member('PATIENT', _PTR_PCF_PATIENT, 7, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('MSA', _MSA, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ERR', _ERR, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('QAK', _QAK, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('QRD', _QRD, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 1, None, member=Member('PATIENT', _PTR_PCF_PATIENT, 7, 1, None, 'group')),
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

    ERR: Optional[List[_ERR]] = Field(
        default=None,
        title="ERR",
        description="Error",
    )

    QAK: Optional[_QAK] = Field(
        default=None,
        title="QAK",
        description="Query Acknowledgment",
    )

    QRD: _QRD = Field(
        title="QRD",
        description="Original-Style Query Definition",
    )

    PATIENT: List[_PTR_PCF_PATIENT] = Field(
        min_length=1,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
