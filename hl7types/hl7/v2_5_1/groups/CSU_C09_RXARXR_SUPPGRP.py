"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: CSU_C09.RXARXR_SUPPGRP
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXA import RXA
from ..segments.RXR import RXR

_RXA = RXA
_RXR = RXR


class CSU_C09_RXARXR_SUPPGRP(HL7Group):
    """HL7 v2 CSU_C09.RXARXR_SUPPGRP group.

    Attributes:
        RXA (RXA): Pharmacy/Treatment Administration, required
        RXR (RXR): Pharmacy/Treatment Route, required
    """

    group_name = 'CSU_C09.RXARXR_SUPPGRP'
    version = '2.5.1'
    declared_members = (
        Member('RXA', _RXA, 1, 1, 1, 'segment'),
        Member('RXR', _RXR, 2, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXA', _RXA, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RXR', _RXR, 2, 1, 1, 'segment')),
        )),
    )

    RXA: _RXA = Field(
        title="RXA",
        description="Pharmacy/Treatment Administration",
    )

    RXR: _RXR = Field(
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    model_config = ConfigDict(populate_by_name=True)
