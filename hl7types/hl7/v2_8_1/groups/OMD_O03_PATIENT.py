"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMD_O03.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1
from ..segments.ARV import ARV
from ..segments.GT1 import GT1
from ..segments.NTE import NTE
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT

from .OMD_O03_INSURANCE import OMD_O03_INSURANCE
from .OMD_O03_PATIENT_VISIT import OMD_O03_PATIENT_VISIT

_AL1 = AL1
_ARV = ARV
_GT1 = GT1
_NTE = NTE
_OMD_O03_INSURANCE = OMD_O03_INSURANCE
_OMD_O03_PATIENT_VISIT = OMD_O03_PATIENT_VISIT
_PD1 = PD1
_PID = PID
_PRT = PRT


class OMD_O03_PATIENT(HL7Group):
    """HL7 v2 OMD_O03.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PATIENT_VISIT (Optional[OMD_O03_PATIENT_VISIT]): optional
        INSURANCE (Optional[List[OMD_O03_INSURANCE]]): optional
        GT1 (Optional[GT1]): Guarantor, optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
    """

    group_name = 'OMD_O03.PATIENT'
    version = '2.8.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('ARV', _ARV, 4, 0, None, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('PATIENT_VISIT', _OMD_O03_PATIENT_VISIT, 6, 0, 1, 'group'),
        Member('INSURANCE', _OMD_O03_INSURANCE, 7, 0, None, 'group'),
        Member('GT1', _GT1, 8, 0, 1, 'segment'),
        Member('AL1', _AL1, 9, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ARV', _ARV, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('PATIENT_VISIT', _OMD_O03_PATIENT_VISIT, 6, 0, 1, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('INSURANCE', _OMD_O03_INSURANCE, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, 1, member=Member('GT1', _GT1, 8, 0, 1, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('AL1', _AL1, 9, 0, None, 'segment')),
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

    PATIENT_VISIT: Optional[_OMD_O03_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    INSURANCE: Optional[List[_OMD_O03_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    GT1: Optional[_GT1] = Field(
        default=None,
        title="GT1",
        description="Guarantor",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    model_config = ConfigDict(populate_by_name=True)
