"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EHC_E15.PAYMENT_REMITTANCE_HEADER_INFO
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PMT import PMT
from ..segments.PYE import PYE

_PMT = PMT
_PYE = PYE


class EHC_E15_PAYMENT_REMITTANCE_HEADER_INFO(HL7Group):
    """HL7 v2 EHC_E15.PAYMENT_REMITTANCE_HEADER_INFO group.

    Attributes:
        PMT (Optional[PMT]): Payment Information, optional
        PYE (Optional[PYE]): Payee Information, optional
    """

    group_name = 'EHC_E15.PAYMENT_REMITTANCE_HEADER_INFO'
    version = '2.8.2'
    declared_members = (
        Member('PMT', _PMT, 1, 0, 1, 'segment'),
        Member('PYE', _PYE, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PMT', _PMT, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PYE', _PYE, 2, 1, 1, 'segment')),
        )),
    )

    PMT: Optional[_PMT] = Field(
        default=None,
        title="PMT",
        description="Payment Information",
    )

    PYE: Optional[_PYE] = Field(
        default=None,
        title="PYE",
        description="Payee Information",
    )

    model_config = ConfigDict(populate_by_name=True)
