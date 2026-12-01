"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: EHC_E24.PSL_ITEM_INFO
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AUT import AUT
from ..segments.PSL import PSL

from .EHC_E24_PAYER_ADJUSTMENT import EHC_E24_PAYER_ADJUSTMENT

_AUT = AUT
_EHC_E24_PAYER_ADJUSTMENT = EHC_E24_PAYER_ADJUSTMENT
_PSL = PSL


class EHC_E24_PSL_ITEM_INFO(HL7Group):
    """HL7 v2 EHC_E24.PSL_ITEM_INFO group.

    Attributes:
        PSL (PSL): Product/Service Line Item, required
        AUT (Optional[AUT]): Authorization Information, optional
        PAYER_ADJUSTMENT (Optional[List[EHC_E24_PAYER_ADJUSTMENT]]): optional
    """

    group_name = 'EHC_E24.PSL_ITEM_INFO'
    version = '2.7.1'
    declared_members = (
        Member('PSL', _PSL, 1, 1, 1, 'segment'),
        Member('AUT', _AUT, 2, 0, 1, 'segment'),
        Member('PAYER_ADJUSTMENT', _EHC_E24_PAYER_ADJUSTMENT, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PSL', _PSL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('AUT', _AUT, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PAYER_ADJUSTMENT', _EHC_E24_PAYER_ADJUSTMENT, 3, 0, None, 'group')),
        )),
    )

    PSL: _PSL = Field(
        title="PSL",
        description="Product/Service Line Item",
    )

    AUT: Optional[_AUT] = Field(
        default=None,
        title="AUT",
        description="Authorization Information",
    )

    PAYER_ADJUSTMENT: Optional[List[_EHC_E24_PAYER_ADJUSTMENT]] = Field(
        default=None,
        title="PAYER_ADJUSTMENT",
    )

    model_config = ConfigDict(populate_by_name=True)
