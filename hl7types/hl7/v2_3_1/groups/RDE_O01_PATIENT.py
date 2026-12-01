"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RDE_O01.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1
from ..segments.GT1 import GT1
from ..segments.NTE import NTE
from ..segments.PD1 import PD1
from ..segments.PID import PID

from .RDE_O01_INSURANCE import RDE_O01_INSURANCE
from .RDE_O01_PATIENT_VISIT import RDE_O01_PATIENT_VISIT

_AL1 = AL1
_GT1 = GT1
_NTE = NTE
_PD1 = PD1
_PID = PID
_RDE_O01_INSURANCE = RDE_O01_INSURANCE
_RDE_O01_PATIENT_VISIT = RDE_O01_PATIENT_VISIT


class RDE_O01_PATIENT(HL7Group):
    """HL7 v2 RDE_O01.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        PD1 (Optional[PD1]): PD1 - patient additional demographic segment, optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        PATIENT_VISIT (Optional[RDE_O01_PATIENT_VISIT]): optional
        INSURANCE (Optional[List[RDE_O01_INSURANCE]]): optional
        GT1 (Optional[GT1]): GT1 - guarantor segment, optional
        AL1 (Optional[List[AL1]]): AL1 - patient allergy information segment, optional
    """

    group_name = 'RDE_O01.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('PATIENT_VISIT', _RDE_O01_PATIENT_VISIT, 4, 0, 1, 'group'),
        Member('INSURANCE', _RDE_O01_INSURANCE, 5, 0, None, 'group'),
        Member('GT1', _GT1, 6, 0, 1, 'segment'),
        Member('AL1', _AL1, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PATIENT_VISIT', _RDE_O01_PATIENT_VISIT, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('INSURANCE', _RDE_O01_INSURANCE, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, 1, member=Member('GT1', _GT1, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('AL1', _AL1, 7, 0, None, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="PD1 - patient additional demographic segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    PATIENT_VISIT: Optional[_RDE_O01_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    INSURANCE: Optional[List[_RDE_O01_INSURANCE]] = Field(
        default=None,
        title="INSURANCE",
    )

    GT1: Optional[_GT1] = Field(
        default=None,
        title="GT1",
        description="GT1 - guarantor segment",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="AL1 - patient allergy information segment",
    )

    model_config = ConfigDict(populate_by_name=True)
