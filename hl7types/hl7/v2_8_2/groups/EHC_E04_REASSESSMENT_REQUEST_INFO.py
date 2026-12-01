"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EHC_E04.REASSESSMENT_REQUEST_INFO
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.IVC import IVC
from ..segments.NTE import NTE

from .EHC_E04_PRODUCT_SERVICE_SECTION import EHC_E04_PRODUCT_SERVICE_SECTION

_EHC_E04_PRODUCT_SERVICE_SECTION = EHC_E04_PRODUCT_SERVICE_SECTION
_IVC = IVC
_NTE = NTE


class EHC_E04_REASSESSMENT_REQUEST_INFO(HL7Group):
    """HL7 v2 EHC_E04.REASSESSMENT_REQUEST_INFO group.

    Attributes:
        IVC (Optional[IVC]): Invoice Segment, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        PRODUCT_SERVICE_SECTION (Optional[List[EHC_E04_PRODUCT_SERVICE_SECTION]]): optional
    """

    group_name = 'EHC_E04.REASSESSMENT_REQUEST_INFO'
    version = '2.8.2'
    declared_members = (
        Member('IVC', _IVC, 1, 0, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('PRODUCT_SERVICE_SECTION', _EHC_E04_PRODUCT_SERVICE_SECTION, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IVC', _IVC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRODUCT_SERVICE_SECTION', _EHC_E04_PRODUCT_SERVICE_SECTION, 3, 0, None, 'group')),
        )),
    )

    IVC: Optional[_IVC] = Field(
        default=None,
        title="IVC",
        description="Invoice Segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PRODUCT_SERVICE_SECTION: Optional[List[_EHC_E04_PRODUCT_SERVICE_SECTION]] = Field(
        default=None,
        title="PRODUCT_SERVICE_SECTION",
    )

    model_config = ConfigDict(populate_by_name=True)
