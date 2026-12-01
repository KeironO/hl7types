"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: PMU_B01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.AFF import AFF
from ..segments.CER import CER
from ..segments.EDU import EDU
from ..segments.EVN import EVN
from ..segments.LAN import LAN
from ..segments.MSH import MSH
from ..segments.NK1 import NK1
from ..segments.ORG import ORG
from ..segments.PRA import PRA
from ..segments.PRT import PRT
from ..segments.ROL import ROL
from ..segments.SFT import SFT
from ..segments.STF import STF
from ..segments.UAC import UAC

_AFF = AFF
_CER = CER
_EDU = EDU
_EVN = EVN
_LAN = LAN
_MSH = MSH
_NK1 = NK1
_ORG = ORG
_PRA = PRA
_PRT = PRT
_ROL = ROL
_SFT = SFT
_STF = STF
_UAC = UAC


class PMU_B01(HL7Message):
    """PMU/ACK - Add personnel record (S15.3.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        EVN (EVN): Event Type, required
        STF (STF): Staff Identification, required
        PRA (Optional[List[PRA]]): Practitioner Detail, optional
        ORG (Optional[List[ORG]]): Practitioner Organization Unit, optional
        AFF (Optional[List[AFF]]): Professional Affiliation, optional
        LAN (Optional[List[LAN]]): Language Detail, optional
        EDU (Optional[List[EDU]]): Educational Detail, optional
        CER (Optional[List[CER]]): Certificate Detail, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
    """

    structure_id = 'PMU_B01'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('EVN', _EVN, 4, 1, 1, 'segment'),
        Member('STF', _STF, 5, 1, 1, 'segment'),
        Member('PRA', _PRA, 6, 0, None, 'segment'),
        Member('ORG', _ORG, 7, 0, None, 'segment'),
        Member('AFF', _AFF, 8, 0, None, 'segment'),
        Member('LAN', _LAN, 9, 0, None, 'segment'),
        Member('EDU', _EDU, 10, 0, None, 'segment'),
        Member('CER', _CER, 11, 0, None, 'segment'),
        Member('NK1', _NK1, 12, 0, None, 'segment'),
        Member('PRT', _PRT, 13, 0, None, 'segment'),
        Member('ROL', _ROL, 14, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('EVN', _EVN, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('STF', _STF, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRA', _PRA, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('ORG', _ORG, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('AFF', _AFF, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('LAN', _LAN, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('EDU', _EDU, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('CER', _CER, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('NK1', _NK1, 12, 0, None, 'segment')),
            Particle('member', (1, 13), 0, None, member=Member('PRT', _PRT, 13, 0, None, 'segment')),
            Particle('member', (1, 14), 0, None, member=Member('ROL', _ROL, 14, 0, None, 'segment')),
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

    PRA: Optional[List[_PRA]] = Field(
        default=None,
        title="PRA",
        description="Practitioner Detail",
    )

    ORG: Optional[List[_ORG]] = Field(
        default=None,
        title="ORG",
        description="Practitioner Organization Unit",
    )

    AFF: Optional[List[_AFF]] = Field(
        default=None,
        title="AFF",
        description="Professional Affiliation",
    )

    LAN: Optional[List[_LAN]] = Field(
        default=None,
        title="LAN",
        description="Language Detail",
    )

    EDU: Optional[List[_EDU]] = Field(
        default=None,
        title="EDU",
        description="Educational Detail",
    )

    CER: Optional[List[_CER]] = Field(
        default=None,
        title="CER",
        description="Certificate Detail",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="Next of Kin / Associated Parties",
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

    model_config = ConfigDict(populate_by_name=True)
