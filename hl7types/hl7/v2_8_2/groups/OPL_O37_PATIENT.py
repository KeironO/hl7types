"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OPL_O37.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1
from ..segments.ARV import ARV
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT

from .OPL_O37_INSURANCE import OPL_O37_INSURANCE
from .OPL_O37_OBSERVATIONS_ON_PATIENT import OPL_O37_OBSERVATIONS_ON_PATIENT

_AL1 = AL1
_ARV = ARV
_OPL_O37_INSURANCE = OPL_O37_INSURANCE
_OPL_O37_OBSERVATIONS_ON_PATIENT = OPL_O37_OBSERVATIONS_ON_PATIENT
_PD1 = PD1
_PID = PID
_PRT = PRT


class OPL_O37_PATIENT(HL7Group):
    """HL7 v2 OPL_O37.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        OBSERVATIONS_ON_PATIENT (Optional[List[OPL_O37_OBSERVATIONS_ON_PATIENT]]): optional
        INSURANCE (Optional[List[OPL_O37_INSURANCE]]): optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
    """

    group_name = 'OPL_O37.PATIENT'
    version = '2.8.2'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('ARV', _ARV, 4, 0, None, 'segment'),
        Member('OBSERVATIONS_ON_PATIENT', _OPL_O37_OBSERVATIONS_ON_PATIENT, 5, 0, None, 'group'),
        Member('INSURANCE', _OPL_O37_INSURANCE, 6, 0, None, 'group'),
        Member('AL1', _AL1, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ARV', _ARV, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('OBSERVATIONS_ON_PATIENT', _OPL_O37_OBSERVATIONS_ON_PATIENT, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('INSURANCE', _OPL_O37_INSURANCE, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('AL1', _AL1, 7, 0, None, 'segment')),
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

    OBSERVATIONS_ON_PATIENT: Optional[List[_OPL_O37_OBSERVATIONS_ON_PATIENT]] = Field(
        default=None,
        title="OBSERVATIONS_ON_PATIENT",
    )

    INSURANCE: Optional[List[_OPL_O37_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    model_config = ConfigDict(populate_by_name=True)
