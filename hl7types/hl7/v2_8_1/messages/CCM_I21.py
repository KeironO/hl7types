"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCM_I21
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.REL import REL
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.CCM_I21_APPOINTMENT_HISTORY import CCM_I21_APPOINTMENT_HISTORY
from ..groups.CCM_I21_CLINICAL_HISTORY import CCM_I21_CLINICAL_HISTORY
from ..groups.CCM_I21_GOAL import CCM_I21_GOAL
from ..groups.CCM_I21_INSURANCE import CCM_I21_INSURANCE
from ..groups.CCM_I21_MEDICATION_HISTORY import CCM_I21_MEDICATION_HISTORY
from ..groups.CCM_I21_PATHWAY import CCM_I21_PATHWAY
from ..groups.CCM_I21_PATIENT_VISITS import CCM_I21_PATIENT_VISITS
from ..groups.CCM_I21_PROBLEM import CCM_I21_PROBLEM

_CCM_I21_APPOINTMENT_HISTORY = CCM_I21_APPOINTMENT_HISTORY
_CCM_I21_CLINICAL_HISTORY = CCM_I21_CLINICAL_HISTORY
_CCM_I21_GOAL = CCM_I21_GOAL
_CCM_I21_INSURANCE = CCM_I21_INSURANCE
_CCM_I21_MEDICATION_HISTORY = CCM_I21_MEDICATION_HISTORY
_CCM_I21_PATHWAY = CCM_I21_PATHWAY
_CCM_I21_PATIENT_VISITS = CCM_I21_PATIENT_VISITS
_CCM_I21_PROBLEM = CCM_I21_PROBLEM
_MSH = MSH
_NK1 = NK1
_PD1 = PD1
_PID = PID
_REL = REL
_SFT = SFT
_UAC = UAC


class CCM_I21(HL7Message):
    """Collaborative Care Message (S11.6.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        INSURANCE (Optional[List[CCM_I21_INSURANCE]]): optional
        APPOINTMENT_HISTORY (Optional[List[CCM_I21_APPOINTMENT_HISTORY]]): optional
        CLINICAL_HISTORY (Optional[List[CCM_I21_CLINICAL_HISTORY]]): optional
        PATIENT_VISITS (List[CCM_I21_PATIENT_VISITS]): required
        MEDICATION_HISTORY (Optional[List[CCM_I21_MEDICATION_HISTORY]]): optional
        PROBLEM (Optional[List[CCM_I21_PROBLEM]]): optional
        GOAL (Optional[List[CCM_I21_GOAL]]): optional
        PATHWAY (Optional[List[CCM_I21_PATHWAY]]): optional
        REL (Optional[List[REL]]): Clinical Relationship Segment, optional
    """

    structure_id = 'CCM_I21'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('PID', _PID, 4, 1, 1, 'segment'),
        Member('PD1', _PD1, 5, 0, 1, 'segment'),
        Member('NK1', _NK1, 6, 0, None, 'segment'),
        Member('INSURANCE', _CCM_I21_INSURANCE, 7, 0, None, 'group'),
        Member('APPOINTMENT_HISTORY', _CCM_I21_APPOINTMENT_HISTORY, 8, 0, None, 'group'),
        Member('CLINICAL_HISTORY', _CCM_I21_CLINICAL_HISTORY, 9, 0, None, 'group'),
        Member('PATIENT_VISITS', _CCM_I21_PATIENT_VISITS, 10, 1, None, 'group'),
        Member('MEDICATION_HISTORY', _CCM_I21_MEDICATION_HISTORY, 11, 0, None, 'group'),
        Member('PROBLEM', _CCM_I21_PROBLEM, 12, 0, None, 'group'),
        Member('GOAL', _CCM_I21_GOAL, 13, 0, None, 'group'),
        Member('PATHWAY', _CCM_I21_PATHWAY, 14, 0, None, 'group'),
        Member('REL', _REL, 15, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('PID', _PID, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PD1', _PD1, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NK1', _NK1, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('INSURANCE', _CCM_I21_INSURANCE, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('APPOINTMENT_HISTORY', _CCM_I21_APPOINTMENT_HISTORY, 8, 0, None, 'group')),
            Particle('member', (1, 9), 0, None, member=Member('CLINICAL_HISTORY', _CCM_I21_CLINICAL_HISTORY, 9, 0, None, 'group')),
            Particle('member', (1, 10), 1, None, member=Member('PATIENT_VISITS', _CCM_I21_PATIENT_VISITS, 10, 1, None, 'group')),
            Particle('member', (1, 11), 0, None, member=Member('MEDICATION_HISTORY', _CCM_I21_MEDICATION_HISTORY, 11, 0, None, 'group')),
            Particle('member', (1, 12), 0, None, member=Member('PROBLEM', _CCM_I21_PROBLEM, 12, 0, None, 'group')),
            Particle('member', (1, 13), 0, None, member=Member('GOAL', _CCM_I21_GOAL, 13, 0, None, 'group')),
            Particle('member', (1, 14), 0, None, member=Member('PATHWAY', _CCM_I21_PATHWAY, 14, 0, None, 'group')),
            Particle('member', (1, 15), 0, None, member=Member('REL', _REL, 15, 0, None, 'segment')),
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

    INSURANCE: Optional[List[_CCM_I21_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    APPOINTMENT_HISTORY: Optional[List[_CCM_I21_APPOINTMENT_HISTORY]] = Field(
        default=None,
        title="APPOINTMENT_HISTORY",
    )

    CLINICAL_HISTORY: Optional[List[_CCM_I21_CLINICAL_HISTORY]] = Field(
        default=None,
        title="CLINICAL_HISTORY",
    )

    PATIENT_VISITS: List[_CCM_I21_PATIENT_VISITS] = Field(
        min_length=1,
        title="PATIENT_VISITS",
    )

    MEDICATION_HISTORY: Optional[List[_CCM_I21_MEDICATION_HISTORY]] = Field(
        default=None,
        title="MEDICATION_HISTORY",
    )

    PROBLEM: Optional[List[_CCM_I21_PROBLEM]] = Field(
        default=None,
        title="PROBLEM",
    )

    GOAL: Optional[List[_CCM_I21_GOAL]] = Field(
        default=None,
        title="GOAL",
    )

    PATHWAY: Optional[List[_CCM_I21_PATHWAY]] = Field(
        default=None,
        title="PATHWAY",
    )

    REL: Optional[List[_REL]] = Field(
        default=None,
        title="REL",
        description="Clinical Relationship Segment",
    )

    model_config = ConfigDict(populate_by_name=True)
