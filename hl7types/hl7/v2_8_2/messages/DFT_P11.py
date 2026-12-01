"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: DFT_P11
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ACC import ACC
from ..segments.DB1 import DB1
from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.EVN import EVN
from ..segments.GT1 import GT1
from ..segments.MSH import MSH
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT
from ..segments.PV1 import PV1
from ..segments.ROL import ROL
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.DFT_P11_COMMON_ORDER import DFT_P11_COMMON_ORDER
from ..groups.DFT_P11_FINANCIAL import DFT_P11_FINANCIAL
from ..groups.DFT_P11_INSURANCE import DFT_P11_INSURANCE
from ..groups.DFT_P11_VISIT import DFT_P11_VISIT

_ACC = ACC
_DB1 = DB1
_DFT_P11_COMMON_ORDER = DFT_P11_COMMON_ORDER
_DFT_P11_FINANCIAL = DFT_P11_FINANCIAL
_DFT_P11_INSURANCE = DFT_P11_INSURANCE
_DFT_P11_VISIT = DFT_P11_VISIT
_DG1 = DG1
_DRG = DRG
_EVN = EVN
_GT1 = GT1
_MSH = MSH
_PD1 = PD1
_PID = PID
_PRT = PRT
_PV1 = PV1
_ROL = ROL
_SFT = SFT
_UAC = UAC


class DFT_P11(HL7Message):
    """DFT/ACK - Post Detail Financial Transactions - New (S6.4.3).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        EVN (EVN): Event Type, required
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
        PV1 (Optional[PV1]): Patient Visit, optional
        VISIT (Optional[DFT_P11_VISIT]): optional
        DB1 (Optional[List[DB1]]): Disability, optional
        COMMON_ORDER (Optional[List[DFT_P11_COMMON_ORDER]]): optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        DRG (Optional[DRG]): Diagnosis Related Group, optional
        GT1 (Optional[List[GT1]]): Guarantor, optional
        INSURANCE (Optional[List[DFT_P11_INSURANCE]]): optional
        ACC (Optional[ACC]): Accident, optional
        FINANCIAL (List[DFT_P11_FINANCIAL]): required
    """

    structure_id = 'DFT_P11'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('EVN', _EVN, 4, 1, 1, 'segment'),
        Member('PID', _PID, 5, 1, 1, 'segment'),
        Member('PD1', _PD1, 6, 0, 1, 'segment'),
        Member('PRT', _PRT, 7, 0, None, 'segment'),
        Member('ROL', _ROL, 8, 0, None, 'segment'),
        Member('PV1', _PV1, 9, 0, 1, 'segment'),
        Member('VISIT', _DFT_P11_VISIT, 10, 0, 1, 'group'),
        Member('DB1', _DB1, 11, 0, None, 'segment'),
        Member('COMMON_ORDER', _DFT_P11_COMMON_ORDER, 12, 0, None, 'group'),
        Member('DG1', _DG1, 13, 0, None, 'segment'),
        Member('DRG', _DRG, 14, 0, 1, 'segment'),
        Member('GT1', _GT1, 15, 0, None, 'segment'),
        Member('INSURANCE', _DFT_P11_INSURANCE, 16, 0, None, 'group'),
        Member('ACC', _ACC, 17, 0, 1, 'segment'),
        Member('FINANCIAL', _DFT_P11_FINANCIAL, 18, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('EVN', _EVN, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('PID', _PID, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('PD1', _PD1, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('PRT', _PRT, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('ROL', _ROL, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, 1, member=Member('PV1', _PV1, 9, 0, 1, 'segment')),
            Particle('member', (1, 10), 0, 1, member=Member('VISIT', _DFT_P11_VISIT, 10, 0, 1, 'group')),
            Particle('member', (1, 11), 0, None, member=Member('DB1', _DB1, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('COMMON_ORDER', _DFT_P11_COMMON_ORDER, 12, 0, None, 'group')),
            Particle('member', (1, 13), 0, None, member=Member('DG1', _DG1, 13, 0, None, 'segment')),
            Particle('member', (1, 14), 0, 1, member=Member('DRG', _DRG, 14, 0, 1, 'segment')),
            Particle('member', (1, 15), 0, None, member=Member('GT1', _GT1, 15, 0, None, 'segment')),
            Particle('member', (1, 16), 0, None, member=Member('INSURANCE', _DFT_P11_INSURANCE, 16, 0, None, 'group')),
            Particle('member', (1, 17), 0, 1, member=Member('ACC', _ACC, 17, 0, 1, 'segment')),
            Particle('member', (1, 18), 1, None, member=Member('FINANCIAL', _DFT_P11_FINANCIAL, 18, 1, None, 'group')),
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

    EVN: _EVN = Field(
        title="EVN",
        description="Event Type",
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

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="Patient Visit",
    )

    VISIT: Optional[_DFT_P11_VISIT] = Field(
        default=None,
        title="VISIT",
    )

    DB1: Optional[List[_DB1]] = Field(
        default=None,
        title="DB1",
        description="Disability",
    )

    COMMON_ORDER: Optional[List[_DFT_P11_COMMON_ORDER]] = Field(
        default=None,
        title="COMMON_ORDER",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    DRG: Optional[_DRG] = Field(
        default=None,
        title="DRG",
        description="Diagnosis Related Group",
    )

    GT1: Optional[List[_GT1]] = Field(
        default=None,
        title="GT1",
        description="Guarantor",
    )

    INSURANCE: Optional[List[_DFT_P11_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    ACC: Optional[_ACC] = Field(
        default=None,
        title="ACC",
        description="Accident",
    )

    FINANCIAL: List[_DFT_P11_FINANCIAL] = Field(
        min_length=1,
        title="FINANCIAL",
    )

    model_config = ConfigDict(populate_by_name=True)
