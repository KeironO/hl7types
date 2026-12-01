"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: EHC_E02.PRODUCT_SERVICE_SECTION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PSS import PSS

from .EHC_E02_PSG import EHC_E02_PSG

_EHC_E02_PSG = EHC_E02_PSG
_PSS = PSS


class EHC_E02_PRODUCT_SERVICE_SECTION(HL7Group):
    """HL7 v2 EHC_E02.PRODUCT_SERVICE_SECTION group.

    Attributes:
        PSS (PSS): Product/Service Section, required
        PSG (Optional[List[EHC_E02_PSG]]): optional
    """

    group_name = 'EHC_E02.PRODUCT_SERVICE_SECTION'
    version = '2.8.1'
    declared_members = (
        Member('PSS', _PSS, 1, 1, 1, 'segment'),
        Member('PSG', _EHC_E02_PSG, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PSS', _PSS, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PSG', _EHC_E02_PSG, 2, 0, None, 'group')),
        )),
    )

    PSS: _PSS = Field(
        title="PSS",
        description="Product/Service Section",
    )

    PSG: Optional[List[_EHC_E02_PSG]] = Field(
        default=None,
        title="PSG",
    )

    model_config = ConfigDict(populate_by_name=True)
