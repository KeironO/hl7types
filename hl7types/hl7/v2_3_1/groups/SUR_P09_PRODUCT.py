"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SUR_P09.PRODUCT
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PDC import PDC
from ..segments.PSH import PSH

_PDC = PDC
_PSH = PSH


class SUR_P09_PRODUCT(HL7Group):
    """HL7 v2 SUR_P09.PRODUCT group.

    Attributes:
        PSH (PSH): PSH - product summary header segment, required
        PDC (PDC): PDC - product detail country segment, required
    """

    group_name = 'SUR_P09.PRODUCT'
    version = '2.3.1'
    declared_members = (
        Member('PSH', _PSH, 1, 1, 1, 'segment'),
        Member('PDC', _PDC, 2, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PSH', _PSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PDC', _PDC, 2, 1, 1, 'segment')),
        )),
    )

    PSH: _PSH = Field(
        title="PSH",
        description="PSH - product summary header segment",
    )

    PDC: _PDC = Field(
        title="PDC",
        description="PDC - product detail country segment",
    )

    model_config = ConfigDict(populate_by_name=True)
