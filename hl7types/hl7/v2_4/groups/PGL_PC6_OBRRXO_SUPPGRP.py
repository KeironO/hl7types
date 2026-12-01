"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: PGL_PC6.OBRRXO_SUPPGRP
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.RXO import RXO

_OBR = OBR
_RXO = RXO


class PGL_PC6_OBRRXO_SUPPGRP(HL7Group):
    """HL7 v2 PGL_PC6.OBRRXO_SUPPGRP group.

    Attributes:
        OBR (Optional[OBR]): Observation Request, optional
        RXO (Optional[RXO]): Pharmacy/Treatment Order, optional
    """

    group_name = 'PGL_PC6.OBRRXO_SUPPGRP'
    version = '2.4'
    declared_members = (
        Member('OBR', _OBR, 1, 0, 1, 'segment'),
        Member('RXO', _RXO, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RXO', _RXO, 2, 1, 1, 'segment')),
        )),
    )

    OBR: Optional[_OBR] = Field(
        default=None,
        title="OBR",
        description="Observation Request",
    )

    RXO: Optional[_RXO] = Field(
        default=None,
        title="RXO",
        description="Pharmacy/Treatment Order",
    )

    model_config = ConfigDict(populate_by_name=True)
