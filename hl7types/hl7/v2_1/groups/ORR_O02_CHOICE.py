"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: ORR_O02.CHOICE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.ORO import ORO
from ..segments.RX1 import RX1

_OBR = OBR
_ORO = ORO
_RX1 = RX1


class ORR_O02_CHOICE(HL7Group):
    """HL7 v2 ORR_O02.CHOICE group.

    Attributes:
        OBR (Optional[OBR]): OBSERVATION REQUEST, optional
        ORO (Optional[ORO]): ORDER OTHER, optional
        RX1 (Optional[RX1]): PHARMACY ORDER, optional
    """

    group_name = 'ORR_O02.CHOICE'
    version = '2.1'
    declared_members = (
        Member('OBR', _OBR, 1, 0, 1, 'segment'),
        Member('ORO', _ORO, 2, 0, 1, 'segment'),
        Member('RX1', _RX1, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('ORO', _ORO, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('RX1', _RX1, 3, 1, 1, 'segment')),
        )),
    )

    OBR: Optional[_OBR] = Field(
        default=None,
        title="OBR",
        description="OBSERVATION REQUEST",
    )

    ORO: Optional[_ORO] = Field(
        default=None,
        title="ORO",
        description="ORDER OTHER",
    )

    RX1: Optional[_RX1] = Field(
        default=None,
        title="RX1",
        description="PHARMACY ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
