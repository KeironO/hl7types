"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CSU_C09.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ARV import ARV
from ..segments.CSR import CSR
from ..segments.NTE import NTE
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT

from .CSU_C09_STUDY_PHASE import CSU_C09_STUDY_PHASE
from .CSU_C09_VISIT import CSU_C09_VISIT

_ARV = ARV
_CSR = CSR
_CSU_C09_STUDY_PHASE = CSU_C09_STUDY_PHASE
_CSU_C09_VISIT = CSU_C09_VISIT
_NTE = NTE
_PD1 = PD1
_PID = PID
_PRT = PRT


class CSU_C09_PATIENT(HL7Group):
    """HL7 v2 CSU_C09.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        VISIT (Optional[CSU_C09_VISIT]): optional
        CSR (CSR): Clinical Study Registration, required
        STUDY_PHASE (List[CSU_C09_STUDY_PHASE]): required
    """

    group_name = 'CSU_C09.PATIENT'
    version = '2.8.2'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('ARV', _ARV, 4, 0, None, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('VISIT', _CSU_C09_VISIT, 6, 0, 1, 'group'),
        Member('CSR', _CSR, 7, 1, 1, 'segment'),
        Member('STUDY_PHASE', _CSU_C09_STUDY_PHASE, 8, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ARV', _ARV, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('VISIT', _CSU_C09_VISIT, 6, 0, 1, 'group')),
            Particle('member', (1, 7), 1, 1, member=Member('CSR', _CSR, 7, 1, 1, 'segment')),
            Particle('member', (1, 8), 1, None, member=Member('STUDY_PHASE', _CSU_C09_STUDY_PHASE, 8, 1, None, 'group')),
        )),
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

    ARV: Optional[List[_ARV]] = Field(
        default=None,
        title="ARV",
        description="Access Restriction",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    VISIT: Optional[_CSU_C09_VISIT] = Field(
        default=None,
        title="VISIT",
    )

    CSR: _CSR = Field(
        title="CSR",
        description="Clinical Study Registration",
    )

    STUDY_PHASE: List[_CSU_C09_STUDY_PHASE] = Field(
        min_length=1,
        title="STUDY_PHASE",
    )

    model_config = ConfigDict(populate_by_name=True)
