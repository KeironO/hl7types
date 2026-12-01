"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EHC_E02
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.EHC_E02_INVOICE_INFORMATION_CANCEL import EHC_E02_INVOICE_INFORMATION_CANCEL

_EHC_E02_INVOICE_INFORMATION_CANCEL = EHC_E02_INVOICE_INFORMATION_CANCEL
_MSH = MSH
_SFT = SFT
_UAC = UAC


class EHC_E02(HL7Message):
    """Cancel HealthCare Services Invoice (S16.3.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[List[UAC]]): User Authentication Credential Segment, optional
        INVOICE_INFORMATION_CANCEL (EHC_E02_INVOICE_INFORMATION_CANCEL): required
    """

    structure_id = 'EHC_E02'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, None, 'segment'),
        Member('INVOICE_INFORMATION_CANCEL', _EHC_E02_INVOICE_INFORMATION_CANCEL, 4, 1, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('UAC', _UAC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('INVOICE_INFORMATION_CANCEL', _EHC_E02_INVOICE_INFORMATION_CANCEL, 4, 1, 1, 'group')),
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

    UAC: Optional[List[_UAC]] = Field(
        default=None,
        title="UAC",
        description="User Authentication Credential Segment",
    )

    INVOICE_INFORMATION_CANCEL: _EHC_E02_INVOICE_INFORMATION_CANCEL = Field(
        title="INVOICE_INFORMATION_CANCEL",
    )

    model_config = ConfigDict(populate_by_name=True)
