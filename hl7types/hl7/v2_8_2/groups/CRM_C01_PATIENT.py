"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CRM_C01.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ARV import ARV
from ..segments.CSP import CSP
from ..segments.CSR import CSR
from ..segments.PID import PID
from ..segments.PRT import PRT

from .CRM_C01_PATIENT_VISIT import CRM_C01_PATIENT_VISIT

_ARV = ARV
_CRM_C01_PATIENT_VISIT = CRM_C01_PATIENT_VISIT
_CSP = CSP
_CSR = CSR
_PID = PID
_PRT = PRT


class CRM_C01_PATIENT(HL7Group):
    """HL7 v2 CRM_C01.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        PATIENT_VISIT (Optional[CRM_C01_PATIENT_VISIT]): optional
        CSR (CSR): Clinical Study Registration, required
        CSP (Optional[List[CSP]]): Clinical Study Phase, optional
    """

    group_name = 'CRM_C01.PATIENT'
    version = '2.8.2'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('ARV', _ARV, 3, 0, None, 'segment'),
        Member('PATIENT_VISIT', _CRM_C01_PATIENT_VISIT, 4, 0, 1, 'group'),
        Member('CSR', _CSR, 5, 1, 1, 'segment'),
        Member('CSP', _CSP, 6, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ARV', _ARV, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PATIENT_VISIT', _CRM_C01_PATIENT_VISIT, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('CSR', _CSR, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('CSP', _CSP, 6, 0, None, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ARV: Optional[List[_ARV]] = Field(
        default=None,
        title="ARV",
        description="Access Restriction",
    )

    PATIENT_VISIT: Optional[_CRM_C01_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    CSR: _CSR = Field(
        title="CSR",
        description="Clinical Study Registration",
    )

    CSP: Optional[List[_CSP]] = Field(
        default=None,
        title="CSP",
        description="Clinical Study Phase",
    )

    model_config = ConfigDict(populate_by_name=True)
