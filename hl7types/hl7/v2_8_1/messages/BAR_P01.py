"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: BAR_P01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EVN import EVN
from ..segments.MSH import MSH
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PRT import PRT
from ..segments.ROL import ROL
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.BAR_P01_VISIT import BAR_P01_VISIT

_BAR_P01_VISIT = BAR_P01_VISIT
_EVN = EVN
_MSH = MSH
_PD1 = PD1
_PID = PID
_PRT = PRT
_ROL = ROL
_SFT = SFT
_UAC = UAC


class BAR_P01(HL7Message):
    """BAR/ACK - Add patient accounts (S6.4.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        EVN (EVN): Event Type, required
        PID (PID): Patient Identification, required
        PD1 (Optional[PD1]): Patient Additional Demographic, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
        VISIT (List[BAR_P01_VISIT]): required
    """

    structure_id = 'BAR_P01'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('EVN', _EVN, 4, 1, 1, 'segment'),
        Member('PID', _PID, 5, 1, 1, 'segment'),
        Member('PD1', _PD1, 6, 0, 1, 'segment'),
        Member('PRT', _PRT, 7, 0, None, 'segment'),
        Member('ROL', _ROL, 8, 0, None, 'segment'),
        Member('VISIT', _BAR_P01_VISIT, 9, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('EVN', _EVN, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('PID', _PID, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('PD1', _PD1, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('PRT', _PRT, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('ROL', _ROL, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 1, None, member=Member('VISIT', _BAR_P01_VISIT, 9, 1, None, 'group')),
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

    EVN: _EVN = Field(
        title="EVN",
        description="Event Type",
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

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    VISIT: List[_BAR_P01_VISIT] = Field(
        min_length=1,
        title="VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
