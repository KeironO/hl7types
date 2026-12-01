"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: BPS_O29.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ARV import ARV
from ..segments.NTE import NTE
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT

from .BPS_O29_PATIENT_VISIT import BPS_O29_PATIENT_VISIT

_ARV = ARV
_BPS_O29_PATIENT_VISIT = BPS_O29_PATIENT_VISIT
_NTE = NTE
_PD1 = PD1
_PID = PID
_PRT = PRT


class BPS_O29_PATIENT(HL7Group):
    """HL7 v2 BPS_O29.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ARV (Optional[List[ARV]]): Access Restriction, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PATIENT_VISIT (Optional[BPS_O29_PATIENT_VISIT]): optional
    """

    group_name = 'BPS_O29.PATIENT'
    version = '2.8.2'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('ARV', _ARV, 4, 0, None, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('PATIENT_VISIT', _BPS_O29_PATIENT_VISIT, 6, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ARV', _ARV, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('PATIENT_VISIT', _BPS_O29_PATIENT_VISIT, 6, 0, 1, 'group')),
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

    PATIENT_VISIT: Optional[_BPS_O29_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
