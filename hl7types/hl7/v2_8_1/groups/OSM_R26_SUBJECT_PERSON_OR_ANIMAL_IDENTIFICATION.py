"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OSM_R26.SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ARV import ARV
from ..segments.NK1 import NK1
from ..segments.PID import PID
from ..segments.PRT import PRT

from .OSM_R26_PATIENT_OBSERVATION import OSM_R26_PATIENT_OBSERVATION

_ARV = ARV
_NK1 = NK1
_OSM_R26_PATIENT_OBSERVATION = OSM_R26_PATIENT_OBSERVATION
_PID = PID
_PRT = PRT


class OSM_R26_SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION(HL7Group):
    """HL7 v2 OSM_R26.SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION group.

    Attributes:
        PID (PID): Patient Identification, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        PATIENT_OBSERVATION (Optional[List[OSM_R26_PATIENT_OBSERVATION]]): optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
    """

    group_name = 'OSM_R26.SUBJECT_PERSON_OR_ANIMAL_IDENTIFICATION'
    version = '2.8.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('ARV', _ARV, 3, 0, None, 'segment'),
        Member('PATIENT_OBSERVATION', _OSM_R26_PATIENT_OBSERVATION, 4, 0, None, 'group'),
        Member('NK1', _NK1, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ARV', _ARV, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PATIENT_OBSERVATION', _OSM_R26_PATIENT_OBSERVATION, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('NK1', _NK1, 5, 0, None, 'segment')),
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

    PATIENT_OBSERVATION: Optional[List[_OSM_R26_PATIENT_OBSERVATION]] = Field(
        default=None,
        title="PATIENT_OBSERVATION",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    model_config = ConfigDict(populate_by_name=True)
