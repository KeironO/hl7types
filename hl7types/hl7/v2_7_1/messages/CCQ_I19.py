"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCQ_I19
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.REL import REL
from ..segments.RF1 import RF1
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.CCQ_I19_PROVIDER_CONTACT import CCQ_I19_PROVIDER_CONTACT

_CCQ_I19_PROVIDER_CONTACT = CCQ_I19_PROVIDER_CONTACT
_MSH = MSH
_REL = REL
_RF1 = RF1
_SFT = SFT
_UAC = UAC


class CCQ_I19(HL7Message):
    """Collaborative Care Query/Collaborative Care Query Update (S11.6.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        RF1 (RF1): Referral Information, required
        PROVIDER_CONTACT (Optional[List[CCQ_I19_PROVIDER_CONTACT]]): optional
        REL (Optional[List[REL]]): Clinical Relationship Segment, optional
    """

    structure_id = 'CCQ_I19'
    version = '2.7.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('RF1', _RF1, 4, 1, 1, 'segment'),
        Member('PROVIDER_CONTACT', _CCQ_I19_PROVIDER_CONTACT, 5, 0, None, 'group'),
        Member('REL', _REL, 6, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('RF1', _RF1, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('PROVIDER_CONTACT', _CCQ_I19_PROVIDER_CONTACT, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('REL', _REL, 6, 0, None, 'segment')),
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

    RF1: _RF1 = Field(
        title="RF1",
        description="Referral Information",
    )

    PROVIDER_CONTACT: Optional[List[_CCQ_I19_PROVIDER_CONTACT]] = Field(
        default=None,
        title="PROVIDER_CONTACT",
    )

    REL: Optional[List[_REL]] = Field(
        default=None,
        title="REL",
        description="Clinical Relationship Segment",
    )

    model_config = ConfigDict(populate_by_name=True)
