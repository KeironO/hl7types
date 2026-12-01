"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORL_O40.SPECIMEN_SHIPMENT
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SHP import SHP

from .ORL_O40_PACKAGE import ORL_O40_PACKAGE

_ORL_O40_PACKAGE = ORL_O40_PACKAGE
_SHP = SHP


class ORL_O40_SPECIMEN_SHIPMENT(HL7Group):
    """HL7 v2 ORL_O40.SPECIMEN_SHIPMENT group.

    Attributes:
        SHP (SHP): Shipment, required
        PACKAGE (List[ORL_O40_PACKAGE]): required
    """

    group_name = 'ORL_O40.SPECIMEN_SHIPMENT'
    version = '2.8.2'
    declared_members = (
        Member('SHP', _SHP, 1, 1, 1, 'segment'),
        Member('PACKAGE', _ORL_O40_PACKAGE, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SHP', _SHP, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PACKAGE', _ORL_O40_PACKAGE, 2, 1, None, 'group')),
        )),
    )

    SHP: _SHP = Field(
        title="SHP",
        description="Shipment",
    )

    PACKAGE: List[_ORL_O40_PACKAGE] = Field(
        min_length=1,
        title="PACKAGE",
    )

    model_config = ConfigDict(populate_by_name=True)
