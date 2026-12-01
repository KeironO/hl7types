"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PRR_PC5.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PID import PID

from .PRR_PC5_PATIENT_VISIT import PRR_PC5_PATIENT_VISIT
from .PRR_PC5_PROBLEM import PRR_PC5_PROBLEM

_PID = PID
_PRR_PC5_PATIENT_VISIT = PRR_PC5_PATIENT_VISIT
_PRR_PC5_PROBLEM = PRR_PC5_PROBLEM


class PRR_PC5_PATIENT(HL7Group):
    """HL7 v2 PRR_PC5.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        PATIENT_VISIT (Optional[PRR_PC5_PATIENT_VISIT]): optional
        PROBLEM (List[PRR_PC5_PROBLEM]): required
    """

    group_name = 'PRR_PC5.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PATIENT_VISIT', _PRR_PC5_PATIENT_VISIT, 2, 0, 1, 'group'),
        Member('PROBLEM', _PRR_PC5_PROBLEM, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PATIENT_VISIT', _PRR_PC5_PATIENT_VISIT, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('PROBLEM', _PRR_PC5_PROBLEM, 3, 1, None, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PATIENT_VISIT: Optional[_PRR_PC5_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    PROBLEM: List[_PRR_PC5_PROBLEM] = Field(
        min_length=1,
        title="PROBLEM",
    )

    model_config = ConfigDict(populate_by_name=True)
