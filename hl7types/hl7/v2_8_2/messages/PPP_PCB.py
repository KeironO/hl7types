"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: PPP_PCB
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.PID import PID
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.PPP_PCB_PATHWAY import PPP_PCB_PATHWAY
from ..groups.PPP_PCB_PATIENT_VISIT import PPP_PCB_PATIENT_VISIT

_MSH = MSH
_PID = PID
_PPP_PCB_PATHWAY = PPP_PCB_PATHWAY
_PPP_PCB_PATIENT_VISIT = PPP_PCB_PATIENT_VISIT
_SFT = SFT
_UAC = UAC


class PPP_PCB(HL7Message):
    """PPP - PC/ pathway (problem-oriented) add (S12.3.3).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        PID (PID): Patient Identification, required
        PATIENT_VISIT (Optional[PPP_PCB_PATIENT_VISIT]): optional
        PATHWAY (List[PPP_PCB_PATHWAY]): required
    """

    structure_id = 'PPP_PCB'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('PID', _PID, 4, 1, 1, 'segment'),
        Member('PATIENT_VISIT', _PPP_PCB_PATIENT_VISIT, 5, 0, 1, 'group'),
        Member('PATHWAY', _PPP_PCB_PATHWAY, 6, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('PID', _PID, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PATIENT_VISIT', _PPP_PCB_PATIENT_VISIT, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('PATHWAY', _PPP_PCB_PATHWAY, 6, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SFT: Optional[List[_SFT]] = Field(
        default=None,
        title="SFT",
        description="Software Segment",
    )

    UAC: Optional[_UAC] = Field(
        default=None,
        title="UAC",
        description="User Authentication Credential Segment",
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    PATIENT_VISIT: Optional[_PPP_PCB_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    PATHWAY: List[_PPP_PCB_PATHWAY] = Field(
        min_length=1,
        title="PATHWAY",
    )

    model_config = ConfigDict(populate_by_name=True)
