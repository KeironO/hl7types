"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OSM_R26.PACKAGE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PAC import PAC
from ..segments.PRT import PRT

from .OSM_R26_SPECIMEN import OSM_R26_SPECIMEN

_OSM_R26_SPECIMEN = OSM_R26_SPECIMEN
_PAC = PAC
_PRT = PRT


class OSM_R26_PACKAGE(HL7Group):
    """HL7 v2 OSM_R26.PACKAGE group.

    Attributes:
        PAC (PAC): Shipment Package, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        SPECIMEN (Optional[List[OSM_R26_SPECIMEN]]): optional
    """

    group_name = 'OSM_R26.PACKAGE'
    version = '2.8.2'
    declared_members = (
        Member('PAC', _PAC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('SPECIMEN', _OSM_R26_SPECIMEN, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PAC', _PAC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('SPECIMEN', _OSM_R26_SPECIMEN, 3, 0, None, 'group')),
        )),
    )

    PAC: _PAC = Field(
        title="PAC",
        description="Shipment Package",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    SPECIMEN: Optional[List[_OSM_R26_SPECIMEN]] = Field(
        default=None,
        title="SPECIMEN",
    )

    model_config = ConfigDict(populate_by_name=True)
