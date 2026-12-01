"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OML_O39.SPECIMEN_SHIPMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SHP import SHP

from .OML_O39_PACKAGE import OML_O39_PACKAGE
from .OML_O39_SHIPMENT_OBSERVATION import OML_O39_SHIPMENT_OBSERVATION

_OML_O39_PACKAGE = OML_O39_PACKAGE
_OML_O39_SHIPMENT_OBSERVATION = OML_O39_SHIPMENT_OBSERVATION
_SHP = SHP


class OML_O39_SPECIMEN_SHIPMENT(HL7Group):
    """HL7 v2 OML_O39.SPECIMEN_SHIPMENT group.

    Attributes:
        SHP (SHP): Shipment, required
        SHIPMENT_OBSERVATION (Optional[List[OML_O39_SHIPMENT_OBSERVATION]]): optional
        PACKAGE (List[OML_O39_PACKAGE]): required
    """

    group_name = 'OML_O39.SPECIMEN_SHIPMENT'
    version = '2.8.2'
    declared_members = (
        Member('SHP', _SHP, 1, 1, 1, 'segment'),
        Member('SHIPMENT_OBSERVATION', _OML_O39_SHIPMENT_OBSERVATION, 2, 0, None, 'group'),
        Member('PACKAGE', _OML_O39_PACKAGE, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SHP', _SHP, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SHIPMENT_OBSERVATION', _OML_O39_SHIPMENT_OBSERVATION, 2, 0, None, 'group')),
            Particle('member', (1, 3), 1, None, member=Member('PACKAGE', _OML_O39_PACKAGE, 3, 1, None, 'group')),
        )),
    )

    SHP: _SHP = Field(
        title="SHP",
        description="Shipment",
    )

    SHIPMENT_OBSERVATION: Optional[List[_OML_O39_SHIPMENT_OBSERVATION]] = Field(
        default=None,
        title="SHIPMENT_OBSERVATION",
    )

    PACKAGE: List[_OML_O39_PACKAGE] = Field(
        min_length=1,
        title="PACKAGE",
    )

    model_config = ConfigDict(populate_by_name=True)
