"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RSP_E22.PSL_ITEM_INFO
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PSL import PSL

_PSL = PSL


class RSP_E22_PSL_ITEM_INFO(HL7Group):
    """HL7 v2 RSP_E22.PSL_ITEM_INFO group.

    Attributes:
        PSL (PSL): Product/Service Line Item, required
    """

    group_name = 'RSP_E22.PSL_ITEM_INFO'
    version = '2.8.2'
    declared_members = (
        Member('PSL', _PSL, 1, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PSL', _PSL, 1, 1, 1, 'segment')),
        )),
    )

    PSL: _PSL = Field(
        title="PSL",
        description="Product/Service Line Item",
    )

    model_config = ConfigDict(populate_by_name=True)
