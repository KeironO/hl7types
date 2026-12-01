"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: EHC_E10.PRODUCT_SERVICE_LINE_INFO
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ADJ import ADJ
from ..segments.PSL import PSL

_ADJ = ADJ
_PSL = PSL


class EHC_E10_PRODUCT_SERVICE_LINE_INFO(HL7Group):
    """HL7 v2 EHC_E10.PRODUCT_SERVICE_LINE_INFO group.

    Attributes:
        PSL (PSL): Product/Service Line Item, required
        ADJ (Optional[List[ADJ]]): Adjustment, optional
    """

    group_name = 'EHC_E10.PRODUCT_SERVICE_LINE_INFO'
    version = '2.8.2'
    declared_members = (
        Member('PSL', _PSL, 1, 1, 1, 'segment'),
        Member('ADJ', _ADJ, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PSL', _PSL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('ADJ', _ADJ, 2, 0, None, 'segment')),
        )),
    )

    PSL: _PSL = Field(
        title="PSL",
        description="Product/Service Line Item",
    )

    ADJ: Optional[List[_ADJ]] = Field(
        default=None,
        title="ADJ",
        description="Adjustment",
    )

    model_config = ConfigDict(populate_by_name=True)
