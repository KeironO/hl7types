"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RGV_O01.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1
from ..segments.NTE import NTE
from ..segments.PID import PID

from .RGV_O01_PATIENT_VISIT import RGV_O01_PATIENT_VISIT

_AL1 = AL1
_NTE = NTE
_PID = PID
_RGV_O01_PATIENT_VISIT = RGV_O01_PATIENT_VISIT


class RGV_O01_PATIENT(HL7Group):
    """HL7 v2 RGV_O01.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        AL1 (Optional[List[AL1]]): AL1 - patient allergy information segment, optional
        PATIENT_VISIT (Optional[RGV_O01_PATIENT_VISIT]): optional
    """

    group_name = 'RGV_O01.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('AL1', _AL1, 3, 0, None, 'segment'),
        Member('PATIENT_VISIT', _RGV_O01_PATIENT_VISIT, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('AL1', _AL1, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PATIENT_VISIT', _RGV_O01_PATIENT_VISIT, 4, 0, 1, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="AL1 - patient allergy information segment",
    )

    PATIENT_VISIT: Optional[_RGV_O01_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
