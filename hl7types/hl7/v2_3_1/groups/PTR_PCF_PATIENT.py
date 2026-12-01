"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PTR_PCF.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PID import PID

from .PTR_PCF_PATHWAY import PTR_PCF_PATHWAY
from .PTR_PCF_PATIENT_VISIT import PTR_PCF_PATIENT_VISIT

_PID = PID
_PTR_PCF_PATHWAY = PTR_PCF_PATHWAY
_PTR_PCF_PATIENT_VISIT = PTR_PCF_PATIENT_VISIT


class PTR_PCF_PATIENT(HL7Group):
    """HL7 v2 PTR_PCF.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        PATIENT_VISIT (Optional[PTR_PCF_PATIENT_VISIT]): optional
        PATHWAY (List[PTR_PCF_PATHWAY]): required
    """

    group_name = 'PTR_PCF.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PATIENT_VISIT', _PTR_PCF_PATIENT_VISIT, 2, 0, 1, 'group'),
        Member('PATHWAY', _PTR_PCF_PATHWAY, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PATIENT_VISIT', _PTR_PCF_PATIENT_VISIT, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('PATHWAY', _PTR_PCF_PATHWAY, 3, 1, None, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PATIENT_VISIT: Optional[_PTR_PCF_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    PATHWAY: List[_PTR_PCF_PATHWAY] = Field(
        min_length=1,
        title="PATHWAY",
    )

    model_config = ConfigDict(populate_by_name=True)
