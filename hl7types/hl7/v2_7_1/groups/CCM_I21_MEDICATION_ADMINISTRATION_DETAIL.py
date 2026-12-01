"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCM_I21.MEDICATION_ADMINISTRATION_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBX import OBX
from ..segments.RXA import RXA
from ..segments.RXR import RXR

_OBX = OBX
_RXA = RXA
_RXR = RXR


class CCM_I21_MEDICATION_ADMINISTRATION_DETAIL(HL7Group):
    """HL7 v2 CCM_I21.MEDICATION_ADMINISTRATION_DETAIL group.

    Attributes:
        RXA (List[RXA]): Pharmacy/Treatment Administration, required
        RXR (RXR): Pharmacy/Treatment Route, required
        OBX (Optional[List[OBX]]): Observation/Result, optional
    """

    group_name = 'CCM_I21.MEDICATION_ADMINISTRATION_DETAIL'
    version = '2.7.1'
    declared_members = (
        Member('RXA', _RXA, 1, 1, None, 'segment'),
        Member('RXR', _RXR, 2, 1, 1, 'segment'),
        Member('OBX', _OBX, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('RXA', _RXA, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RXR', _RXR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('OBX', _OBX, 3, 0, None, 'segment')),
        )),
    )

    RXA: List[_RXA] = Field(
        min_length=1,
        title="RXA",
        description="Pharmacy/Treatment Administration",
    )

    RXR: _RXR = Field(
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    OBX: Optional[List[_OBX]] = Field(
        default=None,
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
