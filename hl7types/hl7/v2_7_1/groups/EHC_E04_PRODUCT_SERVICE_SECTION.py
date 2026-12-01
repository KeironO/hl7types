"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: EHC_E04.PRODUCT_SERVICE_SECTION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PSS import PSS

from .EHC_E04_PRODUCT_SERVICE_GROUP import EHC_E04_PRODUCT_SERVICE_GROUP

_EHC_E04_PRODUCT_SERVICE_GROUP = EHC_E04_PRODUCT_SERVICE_GROUP
_PSS = PSS


class EHC_E04_PRODUCT_SERVICE_SECTION(HL7Group):
    """HL7 v2 EHC_E04.PRODUCT_SERVICE_SECTION group.

    Attributes:
        PSS (PSS): Product/Service Section, required
        PRODUCT_SERVICE_GROUP (Optional[List[EHC_E04_PRODUCT_SERVICE_GROUP]]): optional
    """

    group_name = 'EHC_E04.PRODUCT_SERVICE_SECTION'
    version = '2.7.1'
    declared_members = (
        Member('PSS', _PSS, 1, 1, 1, 'segment'),
        Member('PRODUCT_SERVICE_GROUP', _EHC_E04_PRODUCT_SERVICE_GROUP, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PSS', _PSS, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRODUCT_SERVICE_GROUP', _EHC_E04_PRODUCT_SERVICE_GROUP, 2, 0, None, 'group')),
        )),
    )

    PSS: _PSS = Field(
        title="PSS",
        description="Product/Service Section",
    )

    PRODUCT_SERVICE_GROUP: Optional[List[_EHC_E04_PRODUCT_SERVICE_GROUP]] = Field(
        default=None,
        title="PRODUCT_SERVICE_GROUP",
    )

    model_config = ConfigDict(populate_by_name=True)
