"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: BPS_O29
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.BPS_O29_ORDER import BPS_O29_ORDER
from ..groups.BPS_O29_PATIENT import BPS_O29_PATIENT

_BPS_O29_ORDER = BPS_O29_ORDER
_BPS_O29_PATIENT = BPS_O29_PATIENT
_MSH = MSH
_NTE = NTE
_SFT = SFT
_UAC = UAC


class BPS_O29(HL7Message):
    """BPS - Blood product dispense status (S4.13.3).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PATIENT (Optional[BPS_O29_PATIENT]): optional
        ORDER (List[BPS_O29_ORDER]): required
    """

    structure_id = 'BPS_O29'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('PATIENT', _BPS_O29_PATIENT, 5, 0, 1, 'group'),
        Member('ORDER', _BPS_O29_ORDER, 6, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('PATIENT', _BPS_O29_PATIENT, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('ORDER', _BPS_O29_ORDER, 6, 1, None, 'group')),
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

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PATIENT: Optional[_BPS_O29_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_BPS_O29_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
