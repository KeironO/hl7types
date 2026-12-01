"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RRA_O18.TREATMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRT import PRT
from ..segments.RXA import RXA

_PRT = PRT
_RXA = RXA


class RRA_O18_TREATMENT(HL7Group):
    """HL7 v2 RRA_O18.TREATMENT group.

    Attributes:
        RXA (RXA): Pharmacy/Treatment Administration, required
        PRT (Optional[List[PRT]]): Participation Information, optional
    """

    group_name = 'RRA_O18.TREATMENT'
    version = '2.8.2'
    declared_members = (
        Member('RXA', _RXA, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RXA', _RXA, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
        )),
    )

    RXA: _RXA = Field(
        title="RXA",
        description="Pharmacy/Treatment Administration",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    model_config = ConfigDict(populate_by_name=True)
