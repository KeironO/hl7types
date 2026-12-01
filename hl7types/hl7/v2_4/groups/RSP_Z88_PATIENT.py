"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: RSP_Z88.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PD1 import PD1
from ..segments.PID import PID

from .RSP_Z88_ALLERGY import RSP_Z88_ALLERGY
from .RSP_Z88_COMMON_ORDER import RSP_Z88_COMMON_ORDER

_NTE = NTE
_PD1 = PD1
_PID = PID
_RSP_Z88_ALLERGY = RSP_Z88_ALLERGY
_RSP_Z88_COMMON_ORDER = RSP_Z88_COMMON_ORDER


class RSP_Z88_PATIENT(HL7Group):
    """HL7 v2 RSP_Z88.PATIENT group.

    Attributes:
        PID (PID): Patient identification, required
        PD1 (Optional[PD1]): patient additional demographic, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        ALLERGY (Optional[RSP_Z88_ALLERGY]): optional
        COMMON_ORDER (List[RSP_Z88_COMMON_ORDER]): required
    """

    group_name = 'RSP_Z88.PATIENT'
    version = '2.4'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('ALLERGY', _RSP_Z88_ALLERGY, 4, 0, 1, 'group'),
        Member('COMMON_ORDER', _RSP_Z88_COMMON_ORDER, 5, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('ALLERGY', _RSP_Z88_ALLERGY, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, None, member=Member('COMMON_ORDER', _RSP_Z88_COMMON_ORDER, 5, 1, None, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient identification",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="patient additional demographic",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    ALLERGY: Optional[_RSP_Z88_ALLERGY] = Field(
        default=None,
        title="ALLERGY",
    )

    COMMON_ORDER: List[_RSP_Z88_COMMON_ORDER] = Field(
        min_length=1,
        title="COMMON_ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
