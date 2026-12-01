"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: VXU_V04
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.GT1 import GT1
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.VXU_V04_INSURANCE import VXU_V04_INSURANCE
from ..groups.VXU_V04_ORDER import VXU_V04_ORDER
from ..groups.VXU_V04_PATIENT import VXU_V04_PATIENT

_GT1 = GT1
_MSH = MSH
_NK1 = NK1
_PD1 = PD1
_PID = PID
_SFT = SFT
_UAC = UAC
_VXU_V04_INSURANCE = VXU_V04_INSURANCE
_VXU_V04_ORDER = VXU_V04_ORDER
_VXU_V04_PATIENT = VXU_V04_PATIENT


class VXU_V04(HL7Message):
    """VXU - Unsolicited vaccination record update (S4.A.6).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        PATIENT (Optional[VXU_V04_PATIENT]): optional
        GT1 (Optional[List[GT1]]): Guarantor, optional
        INSURANCE (Optional[List[VXU_V04_INSURANCE]]): optional
        ORDER (Optional[List[VXU_V04_ORDER]]): optional
    """

    structure_id = 'VXU_V04'
    version = '2.7.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('PID', _PID, 4, 1, 1, 'segment'),
        Member('PD1', _PD1, 5, 0, 1, 'segment'),
        Member('NK1', _NK1, 6, 0, None, 'segment'),
        Member('PATIENT', _VXU_V04_PATIENT, 7, 0, 1, 'group'),
        Member('GT1', _GT1, 8, 0, None, 'segment'),
        Member('INSURANCE', _VXU_V04_INSURANCE, 9, 0, None, 'group'),
        Member('ORDER', _VXU_V04_ORDER, 10, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('PID', _PID, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PD1', _PD1, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NK1', _NK1, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('PATIENT', _VXU_V04_PATIENT, 7, 0, 1, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('GT1', _GT1, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('INSURANCE', _VXU_V04_INSURANCE, 9, 0, None, 'group')),
            Particle('member', (1, 10), 0, None, member=Member('ORDER', _VXU_V04_ORDER, 10, 0, None, 'group')),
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

    PATIENT: Optional[_VXU_V04_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="Guarantor",
    )

    INSURANCE: Optional[List[_VXU_V04_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    ORDER: Optional[List[_VXU_V04_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
