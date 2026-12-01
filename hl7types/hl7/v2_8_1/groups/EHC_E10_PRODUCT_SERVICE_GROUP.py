"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: EHC_E10.PRODUCT_SERVICE_GROUP
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PSG import PSG

from .EHC_E10_PRODUCT_SERVICE_LINE_INFO import EHC_E10_PRODUCT_SERVICE_LINE_INFO

_EHC_E10_PRODUCT_SERVICE_LINE_INFO = EHC_E10_PRODUCT_SERVICE_LINE_INFO
_PSG = PSG


class EHC_E10_PRODUCT_SERVICE_GROUP(HL7Group):
    """HL7 v2 EHC_E10.PRODUCT_SERVICE_GROUP group.

    Attributes:
        PSG (PSG): Product/Service Group, required
        PRODUCT_SERVICE_LINE_INFO (List[EHC_E10_PRODUCT_SERVICE_LINE_INFO]): required
    """

    group_name = 'EHC_E10.PRODUCT_SERVICE_GROUP'
    version = '2.8.1'
    declared_members = (
        Member('PSG', _PSG, 1, 1, 1, 'segment'),
        Member('PRODUCT_SERVICE_LINE_INFO', _EHC_E10_PRODUCT_SERVICE_LINE_INFO, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PSG', _PSG, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PRODUCT_SERVICE_LINE_INFO', _EHC_E10_PRODUCT_SERVICE_LINE_INFO, 2, 1, None, 'group')),
        )),
    )

    PSG: _PSG = Field(
        title="PSG",
        description="Product/Service Group",
    )

    PRODUCT_SERVICE_LINE_INFO: List[_EHC_E10_PRODUCT_SERVICE_LINE_INFO] = Field(
        min_length=1,
        title="PRODUCT_SERVICE_LINE_INFO",
    )

    model_config = ConfigDict(populate_by_name=True)
