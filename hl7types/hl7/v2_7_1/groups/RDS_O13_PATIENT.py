"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RDS_O13.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1
from ..segments.NTE import NTE
from ..segments.PID import PID

from .RDS_O13_ADDITIONAL_DEMOGRAPHICS import RDS_O13_ADDITIONAL_DEMOGRAPHICS
from .RDS_O13_PATIENT_VISIT import RDS_O13_PATIENT_VISIT

_AL1 = AL1
_NTE = NTE
_PID = PID
_RDS_O13_ADDITIONAL_DEMOGRAPHICS = RDS_O13_ADDITIONAL_DEMOGRAPHICS
_RDS_O13_PATIENT_VISIT = RDS_O13_PATIENT_VISIT


class RDS_O13_PATIENT(HL7Group):
    """HL7 v2 RDS_O13.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        ADDITIONAL_DEMOGRAPHICS (Optional[RDS_O13_ADDITIONAL_DEMOGRAPHICS]): optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
        PATIENT_VISIT (Optional[RDS_O13_PATIENT_VISIT]): optional
    """

    group_name = 'RDS_O13.PATIENT'
    version = '2.7.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('ADDITIONAL_DEMOGRAPHICS', _RDS_O13_ADDITIONAL_DEMOGRAPHICS, 2, 0, 1, 'group'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('AL1', _AL1, 4, 0, None, 'segment'),
        Member('PATIENT_VISIT', _RDS_O13_PATIENT_VISIT, 5, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ADDITIONAL_DEMOGRAPHICS', _RDS_O13_ADDITIONAL_DEMOGRAPHICS, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('AL1', _AL1, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PATIENT_VISIT', _RDS_O13_PATIENT_VISIT, 5, 0, 1, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    ADDITIONAL_DEMOGRAPHICS: Optional[_RDS_O13_ADDITIONAL_DEMOGRAPHICS] = Field(
        default=None,
        title="ADDITIONAL_DEMOGRAPHICS",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    PATIENT_VISIT: Optional[_RDS_O13_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
