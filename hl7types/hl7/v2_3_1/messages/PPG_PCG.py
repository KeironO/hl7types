"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PPG_PCG
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.PID import PID

from ..groups.PPG_PCG_PATHWAY import PPG_PCG_PATHWAY
from ..groups.PPG_PCG_PATIENT_VISIT import PPG_PCG_PATIENT_VISIT

_MSH = MSH
_PID = PID
_PPG_PCG_PATHWAY = PPG_PCG_PATHWAY
_PPG_PCG_PATIENT_VISIT = PPG_PCG_PATIENT_VISIT


class PPG_PCG(HL7Message):
    """PPG - PC/ Pathway (Goal-Oriented) Add.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        PID (PID): PID - patient identification segment, required
        PATIENT_VISIT (Optional[PPG_PCG_PATIENT_VISIT]): optional
        PATHWAY (List[PPG_PCG_PATHWAY]): required
    """

    structure_id = 'PPG_PCG'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('PID', _PID, 2, 1, 1, 'segment'),
        Member('PATIENT_VISIT', _PPG_PCG_PATIENT_VISIT, 3, 0, 1, 'group'),
        Member('PATHWAY', _PPG_PCG_PATHWAY, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PID', _PID, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PATIENT_VISIT', _PPG_PCG_PATIENT_VISIT, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('PATHWAY', _PPG_PCG_PATHWAY, 4, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PATIENT_VISIT: Optional[_PPG_PCG_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    PATHWAY: List[_PPG_PCG_PATHWAY] = Field(
        min_length=1,
        title="PATHWAY",
    )

    model_config = ConfigDict(populate_by_name=True)
