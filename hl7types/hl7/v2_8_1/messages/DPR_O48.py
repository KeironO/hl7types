"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: DPR_O48
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.DPR_O48_DONATION import DPR_O48_DONATION
from ..groups.DPR_O48_DONATION_ORDER import DPR_O48_DONATION_ORDER
from ..groups.DPR_O48_DONOR import DPR_O48_DONOR

_DPR_O48_DONATION = DPR_O48_DONATION
_DPR_O48_DONATION_ORDER = DPR_O48_DONATION_ORDER
_DPR_O48_DONOR = DPR_O48_DONOR
_MSH = MSH
_SFT = SFT
_UAC = UAC


class DPR_O48(HL7Message):
    """Donation Procedure Message (S4.16.15).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        DONOR (Optional[DPR_O48_DONOR]): optional
        DONATION_ORDER (List[DPR_O48_DONATION_ORDER]): required
        DONATION (Optional[DPR_O48_DONATION]): optional
    """

    structure_id = 'DPR_O48'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('DONOR', _DPR_O48_DONOR, 4, 0, 1, 'group'),
        Member('DONATION_ORDER', _DPR_O48_DONATION_ORDER, 5, 1, None, 'group'),
        Member('DONATION', _DPR_O48_DONATION, 6, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('DONOR', _DPR_O48_DONOR, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, None, member=Member('DONATION_ORDER', _DPR_O48_DONATION_ORDER, 5, 1, None, 'group')),
            Particle('member', (1, 6), 0, 1, member=Member('DONATION', _DPR_O48_DONATION, 6, 0, 1, 'group')),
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

    DONOR: Optional[_DPR_O48_DONOR] = Field(
        default=None,
        title="DONOR",
    )

    DONATION_ORDER: List[_DPR_O48_DONATION_ORDER] = Field(
        min_length=1,
        title="DONATION_ORDER",
    )

    DONATION: Optional[_DPR_O48_DONATION] = Field(
        default=None,
        title="DONATION",
    )

    model_config = ConfigDict(populate_by_name=True)
