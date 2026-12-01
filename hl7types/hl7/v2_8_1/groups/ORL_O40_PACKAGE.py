"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ORL_O40.PACKAGE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PAC import PAC

from .ORL_O40_SPECIMEN_IN_PACKAGE import ORL_O40_SPECIMEN_IN_PACKAGE

_ORL_O40_SPECIMEN_IN_PACKAGE = ORL_O40_SPECIMEN_IN_PACKAGE
_PAC = PAC


class ORL_O40_PACKAGE(HL7Group):
    """HL7 v2 ORL_O40.PACKAGE group.

    Attributes:
        PAC (PAC): Shipment Package, required
        SPECIMEN_IN_PACKAGE (Optional[List[ORL_O40_SPECIMEN_IN_PACKAGE]]): optional
    """

    group_name = 'ORL_O40.PACKAGE'
    version = '2.8.1'
    declared_members = (
        Member('PAC', _PAC, 1, 1, 1, 'segment'),
        Member('SPECIMEN_IN_PACKAGE', _ORL_O40_SPECIMEN_IN_PACKAGE, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PAC', _PAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SPECIMEN_IN_PACKAGE', _ORL_O40_SPECIMEN_IN_PACKAGE, 2, 0, None, 'group')),
        )),
    )

    PAC: _PAC = Field(
        title="PAC",
        description="Shipment Package",
    )

    SPECIMEN_IN_PACKAGE: Optional[List[_ORL_O40_SPECIMEN_IN_PACKAGE]] = Field(
        default=None,
        title="SPECIMEN_IN_PACKAGE",
    )

    model_config = ConfigDict(populate_by_name=True)
