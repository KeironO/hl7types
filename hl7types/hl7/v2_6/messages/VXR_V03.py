"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: VXR_V03
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.GT1 import GT1
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.QRD import QRD
from ..segments.QRF import QRF
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.VXR_V03_INSURANCE import VXR_V03_INSURANCE
from ..groups.VXR_V03_ORDER import VXR_V03_ORDER
from ..groups.VXR_V03_PATIENT_VISIT import VXR_V03_PATIENT_VISIT

_GT1 = GT1
_MSA = MSA
_MSH = MSH
_NK1 = NK1
_PD1 = PD1
_PID = PID
_QRD = QRD
_QRF = QRF
_SFT = SFT
_UAC = UAC
_VXR_V03_INSURANCE = VXR_V03_INSURANCE
_VXR_V03_ORDER = VXR_V03_ORDER
_VXR_V03_PATIENT_VISIT = VXR_V03_PATIENT_VISIT


class VXR_V03(HL7Message):
    """VXR - Vaccination record response (S4.17.5).

    Attributes:
        MSH (MSH): Message Header, required
        MSA (MSA): Message Acknowledgment, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        QRD (QRD): Original-Style Query Definition, required
        QRF (Optional[QRF]): Original style query filter, optional
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        PATIENT_VISIT (Optional[VXR_V03_PATIENT_VISIT]): optional
        GT1 (Optional[List[GT1]]): Guarantor, optional
        INSURANCE (Optional[List[VXR_V03_INSURANCE]]): optional
        ORDER (Optional[List[VXR_V03_ORDER]]): optional
    """

    structure_id = 'VXR_V03'
    version = '2.6'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('SFT', _SFT, 3, 0, None, 'segment'),
        Member('UAC', _UAC, 4, 0, 1, 'segment'),
        Member('QRD', _QRD, 5, 1, 1, 'segment'),
        Member('QRF', _QRF, 6, 0, 1, 'segment'),
        Member('PID', _PID, 7, 1, 1, 'segment'),
        Member('PD1', _PD1, 8, 0, 1, 'segment'),
        Member('NK1', _NK1, 9, 0, None, 'segment'),
        Member('PATIENT_VISIT', _VXR_V03_PATIENT_VISIT, 10, 0, 1, 'group'),
        Member('GT1', _GT1, 11, 0, None, 'segment'),
        Member('INSURANCE', _VXR_V03_INSURANCE, 12, 0, None, 'group'),
        Member('ORDER', _VXR_V03_ORDER, 13, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('SFT', _SFT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('UAC', _UAC, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('QRD', _QRD, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('QRF', _QRF, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 1, 1, member=Member('PID', _PID, 7, 1, 1, 'segment')),
            Particle('member', (1, 8), 0, 1, member=Member('PD1', _PD1, 8, 0, 1, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('NK1', _NK1, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, 1, member=Member('PATIENT_VISIT', _VXR_V03_PATIENT_VISIT, 10, 0, 1, 'group')),
            Particle('member', (1, 11), 0, None, member=Member('GT1', _GT1, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('INSURANCE', _VXR_V03_INSURANCE, 12, 0, None, 'group')),
            Particle('member', (1, 13), 0, None, member=Member('ORDER', _VXR_V03_ORDER, 13, 0, None, 'group')),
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

    QRD: _QRD = Field(
        title="QRD",
        description="Original-Style Query Definition",
    )

    QRF: Optional[_QRF] = Field(
        default=None,
        title="QRF",
        description="Original style query filter",
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="Patient Additional Demographic",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    PATIENT_VISIT: Optional[_VXR_V03_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="Guarantor",
    )

    INSURANCE: Optional[List[_VXR_V03_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    ORDER: Optional[List[_VXR_V03_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
