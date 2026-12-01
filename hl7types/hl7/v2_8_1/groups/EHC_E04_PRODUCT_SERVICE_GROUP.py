"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: EHC_E04.PRODUCT_SERVICE_GROUP
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PSG import PSG
from ..segments.PSL import PSL

_PSG = PSG
_PSL = PSL


class EHC_E04_PRODUCT_SERVICE_GROUP(HL7Group):
    """HL7 v2 EHC_E04.PRODUCT_SERVICE_GROUP group.

    Attributes:
        PSG (PSG): Product/Service Group, required
        PSL (Optional[List[PSL]]): Product/Service Line Item, optional
    """

    group_name = 'EHC_E04.PRODUCT_SERVICE_GROUP'
    version = '2.8.1'
    declared_members = (
        Member('PSG', _PSG, 1, 1, 1, 'segment'),
        Member('PSL', _PSL, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PSG', _PSG, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PSL', _PSL, 2, 0, None, 'segment')),
        )),
    )

    PSG: _PSG = Field(
        title="PSG",
        description="Product/Service Group",
    )

    PSL: Optional[List[_PSL]] = Field(
        default=None,
        title="PSL",
        description="Product/Service Line Item",
    )

    model_config = ConfigDict(populate_by_name=True)
