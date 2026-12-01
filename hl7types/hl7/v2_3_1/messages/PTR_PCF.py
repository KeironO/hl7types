"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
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

from ..groups.PTR_PCF_PATIENT import PTR_PCF_PATIENT

_ERR = ERR
_MSA = MSA
_MSH = MSH
_PTR_PCF_PATIENT = PTR_PCF_PATIENT
_QAK = QAK
_QRD = QRD


class PTR_PCF(HL7Message):
    """PTR - PC/ Pathway (Problem-Oriented) Query Response.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        MSA (MSA): MSA - message acknowledgment segment, required
        ERR (Optional[ERR]): ERR - error segment, optional
        QAK (Optional[QAK]): Query Acknowledgement, optional
        QRD (QRD): QRD - original-style query definition segment, required
        PATIENT (List[PTR_PCF_PATIENT]): required
    """

    structure_id = 'PTR_PCF'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, 1, 'segment'),
        Member('QAK', _QAK, 4, 0, 1, 'segment'),
        Member('QRD', _QRD, 5, 1, 1, 'segment'),
        Member('PATIENT', _PTR_PCF_PATIENT, 6, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ERR', _ERR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('QAK', _QAK, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('QRD', _QRD, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('PATIENT', _PTR_PCF_PATIENT, 6, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="MSA - message acknowledgment segment",
    )

    ERR: Optional[_ERR] = Field(
        default=None,
        title="ERR",
        description="ERR - error segment",
    )

    QAK: Optional[_QAK] = Field(
        default=None,
        title="QAK",
        description="Query Acknowledgement",
    )

    QRD: _QRD = Field(
        title="QRD",
        description="QRD - original-style query definition segment",
    )

    PATIENT: List[_PTR_PCF_PATIENT] = Field(
        min_length=1,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
