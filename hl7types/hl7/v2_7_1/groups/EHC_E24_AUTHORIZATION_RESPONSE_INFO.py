"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: EHC_E24.AUTHORIZATION_RESPONSE_INFO
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.IVC import IVC

from .EHC_E24_PSL_ITEM_INFO import EHC_E24_PSL_ITEM_INFO

_EHC_E24_PSL_ITEM_INFO = EHC_E24_PSL_ITEM_INFO
_IVC = IVC


class EHC_E24_AUTHORIZATION_RESPONSE_INFO(HL7Group):
    """HL7 v2 EHC_E24.AUTHORIZATION_RESPONSE_INFO group.

    Attributes:
        IVC (Optional[IVC]): Invoice Segment, optional
        PSL_ITEM_INFO (Optional[List[EHC_E24_PSL_ITEM_INFO]]): optional
    """

    group_name = 'EHC_E24.AUTHORIZATION_RESPONSE_INFO'
    version = '2.7.1'
    declared_members = (
        Member('IVC', _IVC, 1, 0, 1, 'segment'),
        Member('PSL_ITEM_INFO', _EHC_E24_PSL_ITEM_INFO, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IVC', _IVC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PSL_ITEM_INFO', _EHC_E24_PSL_ITEM_INFO, 2, 1, None, 'group')),
        )),
    )

    IVC: Optional[_IVC] = Field(
        default=None,
        title="IVC",
        description="Invoice Segment",
    )

    PSL_ITEM_INFO: Optional[List[_EHC_E24_PSL_ITEM_INFO]] = Field(
        default=None,
        title="PSL_ITEM_INFO",
    )

    model_config = ConfigDict(populate_by_name=True)
