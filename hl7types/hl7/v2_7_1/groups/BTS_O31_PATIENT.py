"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: BTS_O31.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT

from .BTS_O31_PATIENT_VISIT import BTS_O31_PATIENT_VISIT

_BTS_O31_PATIENT_VISIT = BTS_O31_PATIENT_VISIT
_NTE = NTE
_PD1 = PD1
_PID = PID
_PRT = PRT


class BTS_O31_PATIENT(HL7Group):
    """HL7 v2 BTS_O31.PATIENT group.

    Attributes:
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PATIENT_VISIT (Optional[BTS_O31_PATIENT_VISIT]): optional
    """

    group_name = 'BTS_O31.PATIENT'
    version = '2.7.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('PATIENT_VISIT', _BTS_O31_PATIENT_VISIT, 5, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PATIENT_VISIT', _BTS_O31_PATIENT_VISIT, 5, 0, 1, 'group')),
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

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PATIENT_VISIT: Optional[_BTS_O31_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
