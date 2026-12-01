"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: PMU_B07
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EVN import EVN
from ..segments.MSH import MSH
from ..segments.PRA import PRA
from ..segments.SFT import SFT
from ..segments.STF import STF
from ..segments.UAC import UAC

from ..groups.PMU_B07_CERTIFICATE import PMU_B07_CERTIFICATE

_EVN = EVN
_MSH = MSH
_PMU_B07_CERTIFICATE = PMU_B07_CERTIFICATE
_PRA = PRA
_SFT = SFT
_STF = STF
_UAC = UAC


class PMU_B07(HL7Message):
    """PMU/ACK - Grant Certificate/Permission (S15.3.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        EVN (EVN): Event Type, required
        STF (STF): Staff Identification, required
        PRA (Optional[PRA]): Practitioner Detail, optional
        CERTIFICATE (Optional[List[PMU_B07_CERTIFICATE]]): optional
    """

    structure_id = 'PMU_B07'
    version = '2.7.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('EVN', _EVN, 4, 1, 1, 'segment'),
        Member('STF', _STF, 5, 1, 1, 'segment'),
        Member('PRA', _PRA, 6, 0, 1, 'segment'),
        Member('CERTIFICATE', _PMU_B07_CERTIFICATE, 7, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('EVN', _EVN, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('STF', _STF, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('PRA', _PRA, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('CERTIFICATE', _PMU_B07_CERTIFICATE, 7, 0, None, 'group')),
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

    STF: _STF = Field(
        title="STF",
        description="Staff Identification",
    )

    PRA: Optional[_PRA] = Field(
        default=None,
        title="PRA",
        description="Practitioner Detail",
    )

    CERTIFICATE: Optional[List[_PMU_B07_CERTIFICATE]] = Field(
        default=None,
        title="CERTIFICATE",
    )

    model_config = ConfigDict(populate_by_name=True)
