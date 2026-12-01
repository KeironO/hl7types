"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: DEL_O46
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DON import DON
from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.DEL_O46_DONOR import DEL_O46_DONOR

_DEL_O46_DONOR = DEL_O46_DONOR
_DON = DON
_MSH = MSH
_NTE = NTE
_SFT = SFT
_UAC = UAC


class DEL_O46(HL7Message):
    """Donor Eligiblity Message (S4.16.13).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        DONOR (Optional[DEL_O46_DONOR]): optional
        DON (DON): Donation, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    structure_id = 'DEL_O46'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('DONOR', _DEL_O46_DONOR, 4, 0, 1, 'group'),
        Member('DON', _DON, 5, 1, 1, 'segment'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('DONOR', _DEL_O46_DONOR, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('DON', _DON, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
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

    DONOR: Optional[_DEL_O46_DONOR] = Field(
        default=None,
        title="DONOR",
    )

    DON: _DON = Field(
        title="DON",
        description="Donation",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
