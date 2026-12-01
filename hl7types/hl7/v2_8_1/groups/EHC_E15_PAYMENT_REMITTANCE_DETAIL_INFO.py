"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: EHC_E15.PAYMENT_REMITTANCE_DETAIL_INFO
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.IPR import IPR
from ..segments.IVC import IVC

from .EHC_E15_PRODUCT_SERVICE_SECTION import EHC_E15_PRODUCT_SERVICE_SECTION

_EHC_E15_PRODUCT_SERVICE_SECTION = EHC_E15_PRODUCT_SERVICE_SECTION
_IPR = IPR
_IVC = IVC


class EHC_E15_PAYMENT_REMITTANCE_DETAIL_INFO(HL7Group):
    """HL7 v2 EHC_E15.PAYMENT_REMITTANCE_DETAIL_INFO group.

    Attributes:
        IPR (IPR): Invoice Processing Results, required
        IVC (IVC): Invoice Segment, required
        PRODUCT_SERVICE_SECTION (List[EHC_E15_PRODUCT_SERVICE_SECTION]): required
    """

    group_name = 'EHC_E15.PAYMENT_REMITTANCE_DETAIL_INFO'
    version = '2.8.1'
    declared_members = (
        Member('IPR', _IPR, 1, 1, 1, 'segment'),
        Member('IVC', _IVC, 2, 1, 1, 'segment'),
        Member('PRODUCT_SERVICE_SECTION', _EHC_E15_PRODUCT_SERVICE_SECTION, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IPR', _IPR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('IVC', _IVC, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('PRODUCT_SERVICE_SECTION', _EHC_E15_PRODUCT_SERVICE_SECTION, 3, 1, None, 'group')),
        )),
    )

    IPR: _IPR = Field(
        title="IPR",
        description="Invoice Processing Results",
    )

    IVC: _IVC = Field(
        title="IVC",
        description="Invoice Segment",
    )

    PRODUCT_SERVICE_SECTION: List[_EHC_E15_PRODUCT_SERVICE_SECTION] = Field(
        min_length=1,
        title="PRODUCT_SERVICE_SECTION",
    )

    model_config = ConfigDict(populate_by_name=True)
