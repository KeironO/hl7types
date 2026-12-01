"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RSP_E22.AUTHORIZATION_INFO
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.IVC import IVC
from ..segments.PSG import PSG

from .RSP_E22_PSL_ITEM_INFO import RSP_E22_PSL_ITEM_INFO

_IVC = IVC
_PSG = PSG
_RSP_E22_PSL_ITEM_INFO = RSP_E22_PSL_ITEM_INFO


class RSP_E22_AUTHORIZATION_INFO(HL7Group):
    """HL7 v2 RSP_E22.AUTHORIZATION_INFO group.

    Attributes:
        IVC (IVC): Invoice Segment, required
        PSG (PSG): Product/Service Group, required
        PSL_ITEM_INFO (List[RSP_E22_PSL_ITEM_INFO]): required
    """

    group_name = 'RSP_E22.AUTHORIZATION_INFO'
    version = '2.7.1'
    declared_members = (
        Member('IVC', _IVC, 1, 1, 1, 'segment'),
        Member('PSG', _PSG, 2, 1, 1, 'segment'),
        Member('PSL_ITEM_INFO', _RSP_E22_PSL_ITEM_INFO, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IVC', _IVC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PSG', _PSG, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('PSL_ITEM_INFO', _RSP_E22_PSL_ITEM_INFO, 3, 1, None, 'group')),
        )),
    )

    IVC: _IVC = Field(
        title="IVC",
        description="Invoice Segment",
    )

    PSG: _PSG = Field(
        title="PSG",
        description="Product/Service Group",
    )

    PSL_ITEM_INFO: List[_RSP_E22_PSL_ITEM_INFO] = Field(
        min_length=1,
        title="PSL_ITEM_INFO",
    )

    model_config = ConfigDict(populate_by_name=True)
