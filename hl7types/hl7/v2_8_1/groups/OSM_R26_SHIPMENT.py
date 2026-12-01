"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OSM_R26.SHIPMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRT import PRT
from ..segments.SHP import SHP

from .OSM_R26_PACKAGE import OSM_R26_PACKAGE
from .OSM_R26_SHIPPING_OBSERVATION import OSM_R26_SHIPPING_OBSERVATION

_OSM_R26_PACKAGE = OSM_R26_PACKAGE
_OSM_R26_SHIPPING_OBSERVATION = OSM_R26_SHIPPING_OBSERVATION
_PRT = PRT
_SHP = SHP


class OSM_R26_SHIPMENT(HL7Group):
    """HL7 v2 OSM_R26.SHIPMENT group.

    Attributes:
        SHP (SHP): Shipment, required
        PRT (List[PRT]): Participation Information, required
        SHIPPING_OBSERVATION (Optional[List[OSM_R26_SHIPPING_OBSERVATION]]): optional
        PACKAGE (List[OSM_R26_PACKAGE]): required
    """

    group_name = 'OSM_R26.SHIPMENT'
    version = '2.8.1'
    declared_members = (
        Member('SHP', _SHP, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 1, None, 'segment'),
        Member('SHIPPING_OBSERVATION', _OSM_R26_SHIPPING_OBSERVATION, 3, 0, None, 'group'),
        Member('PACKAGE', _OSM_R26_PACKAGE, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SHP', _SHP, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PRT', _PRT, 2, 1, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('SHIPPING_OBSERVATION', _OSM_R26_SHIPPING_OBSERVATION, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('PACKAGE', _OSM_R26_PACKAGE, 4, 1, None, 'group')),
        )),
    )

    SHP: _SHP = Field(
        title="SHP",
        description="Shipment",
    )

    PRT: List[_PRT] = Field(
        min_length=1,
        title="PRT",
        description="Participation Information",
    )

    SHIPPING_OBSERVATION: Optional[List[_OSM_R26_SHIPPING_OBSERVATION]] = Field(
        default=None,
        title="SHIPPING_OBSERVATION",
    )

    PACKAGE: List[_OSM_R26_PACKAGE] = Field(
        min_length=1,
        title="PACKAGE",
    )

    model_config = ConfigDict(populate_by_name=True)
