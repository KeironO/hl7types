"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: EHC_E15
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.EHC_E15_ADJUSTMENT_PAYEE import EHC_E15_ADJUSTMENT_PAYEE
from ..groups.EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO import EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO
from ..groups.EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO import EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO

_EHC_E15_ADJUSTMENT_PAYEE = EHC_E15_ADJUSTMENT_PAYEE
_EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO = EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO
_EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO = EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO
_MSH = MSH
_SFT = SFT
_UAC = UAC


class EHC_E15(HL7Message):
    """Payment/Remittance Advice (S16.3.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[List[UAC]]): User Authentication Credential Segment, optional
        PAYMENT_REMITTANCE_HEADER_INFO (EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO): required
        PAYMENT_REMITTANCE_DETAIL_INFO (Optional[List[EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO]]): optional
        ADJUSTMENT_PAYEE (Optional[List[EHC_E15_ADJUSTMENT_PAYEE]]): optional
    """

    structure_id = 'EHC_E15'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, None, 'segment'),
        Member('PAYMENT_REMITTANCE_HEADER_INFO', _EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO, 4, 1, 1, 'group'),
        Member('PAYMENT_REMITTANCE_DETAIL_INFO', _EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO, 5, 0, None, 'group'),
        Member('ADJUSTMENT_PAYEE', _EHC_E15_ADJUSTMENT_PAYEE, 6, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('UAC', _UAC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('PAYMENT_REMITTANCE_HEADER_INFO', _EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO, 4, 1, 1, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PAYMENT_REMITTANCE_DETAIL_INFO', _EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('ADJUSTMENT_PAYEE', _EHC_E15_ADJUSTMENT_PAYEE, 6, 0, None, 'group')),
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

    PAYMENT_REMITTANCE_HEADER_INFO: _EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO = Field(
        title="PAYMENT_REMITTANCE_HEADER_INFO",
    )

    PAYMENT_REMITTANCE_DETAIL_INFO: Optional[List[_EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO]] = Field(
        default=None,
        title="PAYMENT_REMITTANCE_DETAIL_INFO",
    )

    ADJUSTMENT_PAYEE: Optional[List[_EHC_E15_ADJUSTMENT_PAYEE]] = Field(
        default=None,
        title="ADJUSTMENT_PAYEE",
    )

    model_config = ConfigDict(populate_by_name=True)
