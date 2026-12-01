"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCI_I22
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.REL import REL
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.CCI_I22_APPOINTMENT_HISTORY import CCI_I22_APPOINTMENT_HISTORY
from ..groups.CCI_I22_CLINICAL_HISTORY import CCI_I22_CLINICAL_HISTORY
from ..groups.CCI_I22_GOAL import CCI_I22_GOAL
from ..groups.CCI_I22_INSURANCE import CCI_I22_INSURANCE
from ..groups.CCI_I22_MEDICATION_HISTORY import CCI_I22_MEDICATION_HISTORY
from ..groups.CCI_I22_PATHWAY import CCI_I22_PATHWAY
from ..groups.CCI_I22_PATIENT_VISITS import CCI_I22_PATIENT_VISITS
from ..groups.CCI_I22_PROBLEM import CCI_I22_PROBLEM

_CCI_I22_APPOINTMENT_HISTORY = CCI_I22_APPOINTMENT_HISTORY
_CCI_I22_CLINICAL_HISTORY = CCI_I22_CLINICAL_HISTORY
_CCI_I22_GOAL = CCI_I22_GOAL
_CCI_I22_INSURANCE = CCI_I22_INSURANCE
_CCI_I22_MEDICATION_HISTORY = CCI_I22_MEDICATION_HISTORY
_CCI_I22_PATHWAY = CCI_I22_PATHWAY
_CCI_I22_PATIENT_VISITS = CCI_I22_PATIENT_VISITS
_CCI_I22_PROBLEM = CCI_I22_PROBLEM
_ERR = ERR
_MSA = MSA
_MSH = MSH
_NK1 = NK1
_PD1 = PD1
_PID = PID
_REL = REL
_SFT = SFT
_UAC = UAC


class CCI_I22(HL7Message):
    """Collaborative Care Fetch / Collaborative Care Information (S11.6.2).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[List[ERR]]): Error, optional
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        INSURANCE (Optional[List[CCI_I22_INSURANCE]]): optional
        APPOINTMENT_HISTORY (Optional[List[CCI_I22_APPOINTMENT_HISTORY]]): optional
        CLINICAL_HISTORY (Optional[List[CCI_I22_CLINICAL_HISTORY]]): optional
        PATIENT_VISITS (List[CCI_I22_PATIENT_VISITS]): required
        MEDICATION_HISTORY (Optional[List[CCI_I22_MEDICATION_HISTORY]]): optional
        PROBLEM (Optional[List[CCI_I22_PROBLEM]]): optional
        GOAL (Optional[List[CCI_I22_GOAL]]): optional
        PATHWAY (Optional[List[CCI_I22_PATHWAY]]): optional
        REL (Optional[List[REL]]): Clinical Relationship Segment, optional
    """

    structure_id = 'CCI_I22'
    version = '2.7.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('MSA', _MSA, 4, 1, 1, 'segment'),
        Member('ERR', _ERR, 5, 0, None, 'segment'),
        Member('PID', _PID, 6, 1, 1, 'segment'),
        Member('PD1', _PD1, 7, 0, 1, 'segment'),
        Member('NK1', _NK1, 8, 0, None, 'segment'),
        Member('INSURANCE', _CCI_I22_INSURANCE, 9, 0, None, 'group'),
        Member('APPOINTMENT_HISTORY', _CCI_I22_APPOINTMENT_HISTORY, 10, 0, None, 'group'),
        Member('CLINICAL_HISTORY', _CCI_I22_CLINICAL_HISTORY, 11, 0, None, 'group'),
        Member('PATIENT_VISITS', _CCI_I22_PATIENT_VISITS, 12, 1, None, 'group'),
        Member('MEDICATION_HISTORY', _CCI_I22_MEDICATION_HISTORY, 13, 0, None, 'group'),
        Member('PROBLEM', _CCI_I22_PROBLEM, 14, 0, None, 'group'),
        Member('GOAL', _CCI_I22_GOAL, 15, 0, None, 'group'),
        Member('PATHWAY', _CCI_I22_PATHWAY, 16, 0, None, 'group'),
        Member('REL', _REL, 17, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('MSA', _MSA, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('ERR', _ERR, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('PID', _PID, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('PD1', _PD1, 7, 0, 1, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('NK1', _NK1, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('INSURANCE', _CCI_I22_INSURANCE, 9, 0, None, 'group')),
            Particle('member', (1, 10), 0, None, member=Member('APPOINTMENT_HISTORY', _CCI_I22_APPOINTMENT_HISTORY, 10, 0, None, 'group')),
            Particle('member', (1, 11), 0, None, member=Member('CLINICAL_HISTORY', _CCI_I22_CLINICAL_HISTORY, 11, 0, None, 'group')),
            Particle('member', (1, 12), 1, None, member=Member('PATIENT_VISITS', _CCI_I22_PATIENT_VISITS, 12, 1, None, 'group')),
            Particle('member', (1, 13), 0, None, member=Member('MEDICATION_HISTORY', _CCI_I22_MEDICATION_HISTORY, 13, 0, None, 'group')),
            Particle('member', (1, 14), 0, None, member=Member('PROBLEM', _CCI_I22_PROBLEM, 14, 0, None, 'group')),
            Particle('member', (1, 15), 0, None, member=Member('GOAL', _CCI_I22_GOAL, 15, 0, None, 'group')),
            Particle('member', (1, 16), 0, None, member=Member('PATHWAY', _CCI_I22_PATHWAY, 16, 0, None, 'group')),
            Particle('member', (1, 17), 0, None, member=Member('REL', _REL, 17, 0, None, 'segment')),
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

    MSA: _MSA = Field(
        title="MSA",
        description="Message Acknowledgment",
    )

    ERR: Optional[List[_ERR]] = Field(
        default=None,
        title="ERR",
        description="Error",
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

    INSURANCE: Optional[List[_CCI_I22_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    APPOINTMENT_HISTORY: Optional[List[_CCI_I22_APPOINTMENT_HISTORY]] = Field(
        default=None,
        title="APPOINTMENT_HISTORY",
    )

    CLINICAL_HISTORY: Optional[List[_CCI_I22_CLINICAL_HISTORY]] = Field(
        default=None,
        title="CLINICAL_HISTORY",
    )

    PATIENT_VISITS: List[_CCI_I22_PATIENT_VISITS] = Field(
        min_length=1,
        title="PATIENT_VISITS",
    )

    MEDICATION_HISTORY: Optional[List[_CCI_I22_MEDICATION_HISTORY]] = Field(
        default=None,
        title="MEDICATION_HISTORY",
    )

    PROBLEM: Optional[List[_CCI_I22_PROBLEM]] = Field(
        default=None,
        title="PROBLEM",
    )

    GOAL: Optional[List[_CCI_I22_GOAL]] = Field(
        default=None,
        title="GOAL",
    )

    PATHWAY: Optional[List[_CCI_I22_PATHWAY]] = Field(
        default=None,
        title="PATHWAY",
    )

    REL: Optional[List[_REL]] = Field(
        default=None,
        title="REL",
        description="Clinical Relationship Segment",
    )

    model_config = ConfigDict(populate_by_name=True)
