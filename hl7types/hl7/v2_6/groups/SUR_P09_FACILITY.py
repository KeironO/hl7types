"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: SUR_P09.FACILITY
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ED import ED
from ..segments.FAC import FAC
from ..segments.PSH import PSH

from .SUR_P09_FACILITY_DETAIL import SUR_P09_FACILITY_DETAIL
from .SUR_P09_PRODUCT import SUR_P09_PRODUCT

_ED = ED
_FAC = FAC
_PSH = PSH
_SUR_P09_FACILITY_DETAIL = SUR_P09_FACILITY_DETAIL
_SUR_P09_PRODUCT = SUR_P09_PRODUCT


class SUR_P09_FACILITY(HL7Group):
    """HL7 v2 SUR_P09.FACILITY group.

    Attributes:
        FAC (FAC): Facility, required
        PRODUCT (List[SUR_P09_PRODUCT]): required
        PSH (PSH): Product Summary Header, required
        FACILITY_DETAIL (List[SUR_P09_FACILITY_DETAIL]): required
        ED (ED): Encapsulated Data (wrong segment), required
    """

    group_name = 'SUR_P09.FACILITY'
    version = '2.6'
    declared_members = (
        Member('FAC', _FAC, 1, 1, 1, 'segment'),
        Member('PRODUCT', _SUR_P09_PRODUCT, 2, 1, None, 'group'),
        Member('PSH', _PSH, 3, 1, 1, 'segment'),
        Member('FACILITY_DETAIL', _SUR_P09_FACILITY_DETAIL, 4, 1, None, 'group'),
        Member('ED', _ED, 5, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('FAC', _FAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PRODUCT', _SUR_P09_PRODUCT, 2, 1, None, 'group')),
            Particle('member', (1, 3), 1, 1, member=Member('PSH', _PSH, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('FACILITY_DETAIL', _SUR_P09_FACILITY_DETAIL, 4, 1, None, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('ED', _ED, 5, 1, 1, 'segment')),
        )),
    )

    FAC: _FAC = Field(
        title="FAC",
        description="Facility",
    )

    PRODUCT: List[_SUR_P09_PRODUCT] = Field(
        min_length=1,
        title="PRODUCT",
    )

    PSH: _PSH = Field(
        title="PSH",
        description="Product Summary Header",
    )

    FACILITY_DETAIL: List[_SUR_P09_FACILITY_DETAIL] = Field(
        min_length=1,
        title="FACILITY_DETAIL",
    )

    ED: _ED = Field(
        title="ED",
        description="Encapsulated Data (wrong segment)",
    )

    model_config = ConfigDict(populate_by_name=True)
