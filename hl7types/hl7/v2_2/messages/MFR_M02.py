"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: MFR_M02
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
from ..segments.QRD import QRD
from ..segments.QRF import QRF

from ..groups.MFR_M02_MF_STAFF import MFR_M02_MF_STAFF

_DSC = DSC
_ERR = ERR
_MFI = MFI
_MFR_M02_MF_STAFF = MFR_M02_MF_STAFF
_MSA = MSA
_MSH = MSH
_QRD = QRD
_QRF = QRF


class MFR_M02(HL7Message):
    """HL7 v2 MFR_M02 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        MSA (MSA): MESSAGE ACKNOWLEDGMENT, required
        ERR (Optional[ERR]): ERROR, optional
        QRD (QRD): QUERY DEFINITION, required
        QRF (Optional[QRF]): QUERY FILTER, optional
        MFI (MFI): MASTER FILE IDENTIFICATION, required
        MF_STAFF (List[MFR_M02_MF_STAFF]): required
        DSC (Optional[DSC]): CONTINUATION POINTER, optional
    """

    structure_id = 'MFR_M02'
    version = '2.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, 1, 'segment'),
        Member('QRD', _QRD, 4, 1, 1, 'segment'),
        Member('QRF', _QRF, 5, 0, 1, 'segment'),
        Member('MFI', _MFI, 6, 1, 1, 'segment'),
        Member('MF_STAFF', _MFR_M02_MF_STAFF, 7, 1, None, 'group'),
        Member('DSC', _DSC, 8, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ERR', _ERR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('QRD', _QRD, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('QRF', _QRF, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('MFI', _MFI, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 1, None, member=Member('MF_STAFF', _MFR_M02_MF_STAFF, 7, 1, None, 'group')),
            Particle('member', (1, 8), 0, 1, member=Member('DSC', _DSC, 8, 0, 1, 'segment')),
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

    QRD: _QRD = Field(
        title="QRD",
        description="QUERY DEFINITION",
    )

    QRF: Optional[_QRF] = Field(
        default=None,
        title="QRF",
        description="QUERY FILTER",
    )

    MFI: _MFI = Field(
        title="MFI",
        description="MASTER FILE IDENTIFICATION",
    )

    MF_STAFF: List[_MFR_M02_MF_STAFF] = Field(
        min_length=1,
        title="MF_STAFF",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="CONTINUATION POINTER",
    )

    model_config = ConfigDict(populate_by_name=True)
