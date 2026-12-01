"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: OSR_Q06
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
from ..segments.NTE import NTE
from ..segments.QRD import QRD
from ..segments.QRF import QRF
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.OSR_Q06_RESPONSE import OSR_Q06_RESPONSE

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_NTE = NTE
_OSR_Q06_RESPONSE = OSR_Q06_RESPONSE
_QRD = QRD
_QRF = QRF
_SFT = SFT
_UAC = UAC


class OSR_Q06(HL7Message):
    """OSQ/OSR - Query for order status (S4.4.3).

    Attributes:
        MSH (MSH): Message Header, required
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[List[ERR]]): Error, optional
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        QRD (QRD): Original-Style Query Definition, required
        QRF (Optional[QRF]): Original style query filter, optional
        RESPONSE (Optional[OSR_Q06_RESPONSE]): optional
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'OSR_Q06'
    version = '2.6'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, None, 'segment'),
        Member('SFT', _SFT, 4, 0, None, 'segment'),
        Member('UAC', _UAC, 5, 0, 1, 'segment'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
        Member('QRD', _QRD, 7, 1, 1, 'segment'),
        Member('QRF', _QRF, 8, 0, 1, 'segment'),
        Member('RESPONSE', _OSR_Q06_RESPONSE, 9, 0, 1, 'group'),
        Member('DSC', _DSC, 10, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ERR', _ERR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('SFT', _SFT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('UAC', _UAC, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 1, 1, member=Member('QRD', _QRD, 7, 1, 1, 'segment')),
            Particle('member', (1, 8), 0, 1, member=Member('QRF', _QRF, 8, 0, 1, 'segment')),
            Particle('member', (1, 9), 0, 1, member=Member('RESPONSE', _OSR_Q06_RESPONSE, 9, 0, 1, 'group')),
            Particle('member', (1, 10), 0, 1, member=Member('DSC', _DSC, 10, 0, 1, 'segment')),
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

    ERR: Optional[List[_ERR]] = Field(
        default=None,
        title="ERR",
        description="Error",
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

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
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

    RESPONSE: Optional[_OSR_Q06_RESPONSE] = Field(
        default=None,
        title="RESPONSE",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
