"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RRA_O18.ADMINISTRATION
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXR import RXR

from .RRA_O18_TREATMENT import RRA_O18_TREATMENT

_RRA_O18_TREATMENT = RRA_O18_TREATMENT
_RXR = RXR


class RRA_O18_ADMINISTRATION(HL7Group):
    """HL7 v2 RRA_O18.ADMINISTRATION group.

    Attributes:
        TREATMENT (List[RRA_O18_TREATMENT]): required
        RXR (RXR): Pharmacy/Treatment Route, required
    """

    group_name = 'RRA_O18.ADMINISTRATION'
    version = '2.8.1'
    declared_members = (
        Member('TREATMENT', _RRA_O18_TREATMENT, 1, 1, None, 'group'),
        Member('RXR', _RXR, 2, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('TREATMENT', _RRA_O18_TREATMENT, 1, 1, None, 'group')),
            Particle('member', (1, 2), 1, 1, member=Member('RXR', _RXR, 2, 1, 1, 'segment')),
        )),
    )

    TREATMENT: List[_RRA_O18_TREATMENT] = Field(
        min_length=1,
        title="TREATMENT",
    )

    RXR: _RXR = Field(
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    model_config = ConfigDict(populate_by_name=True)
