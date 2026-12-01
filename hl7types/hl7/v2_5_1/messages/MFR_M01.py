"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MFR_M01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.ERR import ERR
from ..segments.MFI import MFI
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.QAK import QAK
from ..segments.QRD import QRD
from ..segments.QRF import QRF
from ..segments.SFT import SFT

from ..groups.MFR_M01_MF_QUERY import MFR_M01_MF_QUERY

_DSC = DSC
_ERR = ERR
_MFI = MFI
_MFR_M01_MF_QUERY = MFR_M01_MF_QUERY
_MSA = MSA
_MSH = MSH
_QAK = QAK
_QRD = QRD
_QRF = QRF
_SFT = SFT


class MFR_M01(HL7Message):
    """MFN/MFK - Master file not otherwise specified (for backward compatibility only) (S8.10.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[List[ERR]]): Error, optional
        QAK (Optional[QAK]): Query Acknowledgment, optional
        QRD (QRD): Original-Style Query Definition, required
        QRF (Optional[QRF]): Original style query filter, optional
        MFI (MFI): Master File Identification, required
        MF_QUERY (List[MFR_M01_MF_QUERY]): required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'MFR_M01'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('MSA', _MSA, 3, 1, 1, 'segment'),
        Member('ERR', _ERR, 4, 0, None, 'segment'),
        Member('QAK', _QAK, 5, 0, 1, 'segment'),
        Member('QRD', _QRD, 6, 1, 1, 'segment'),
        Member('QRF', _QRF, 7, 0, 1, 'segment'),
        Member('MFI', _MFI, 8, 1, 1, 'segment'),
        Member('MF_QUERY', _MFR_M01_MF_QUERY, 9, 1, None, 'group'),
        Member('DSC', _DSC, 10, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('MSA', _MSA, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ERR', _ERR, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('QAK', _QAK, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('QRD', _QRD, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('QRF', _QRF, 7, 0, 1, 'segment')),
            Particle('member', (1, 8), 1, 1, member=Member('MFI', _MFI, 8, 1, 1, 'segment')),
            Particle('member', (1, 9), 1, None, member=Member('MF_QUERY', _MFR_M01_MF_QUERY, 9, 1, None, 'group')),
            Particle('member', (1, 10), 0, 1, member=Member('DSC', _DSC, 10, 0, 1, 'segment')),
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

    QRF: Optional[_QRF] = Field(
        default=None,
        title="QRF",
        description="Original style query filter",
    )

    MFI: _MFI = Field(
        title="MFI",
        description="Master File Identification",
    )

    MF_QUERY: List[_MFR_M01_MF_QUERY] = Field(
        min_length=1,
        title="MF_QUERY",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
