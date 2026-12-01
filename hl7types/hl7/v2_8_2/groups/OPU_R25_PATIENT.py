"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OPU_R25.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ARV import ARV
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT

from .OPU_R25_PATIENT_OBSERVATION import OPU_R25_PATIENT_OBSERVATION

_ARV = ARV
_OPU_R25_PATIENT_OBSERVATION = OPU_R25_PATIENT_OBSERVATION
_PD1 = PD1
_PID = PID
_PRT = PRT


class OPU_R25_PATIENT(HL7Group):
    """HL7 v2 OPU_R25.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        PATIENT_OBSERVATION (Optional[List[OPU_R25_PATIENT_OBSERVATION]]): optional
    """

    group_name = 'OPU_R25.PATIENT'
    version = '2.8.2'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('ARV', _ARV, 4, 0, None, 'segment'),
        Member('PATIENT_OBSERVATION', _OPU_R25_PATIENT_OBSERVATION, 5, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ARV', _ARV, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('PATIENT_OBSERVATION', _OPU_R25_PATIENT_OBSERVATION, 5, 0, None, 'group')),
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

    PATIENT_OBSERVATION: Optional[List[_OPU_R25_PATIENT_OBSERVATION]] = Field(
        default=None,
        title="PATIENT_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
