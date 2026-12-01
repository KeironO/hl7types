"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CQU_I19.MEDICATION_ADMINISTRATION_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.RXA import RXA
from ..segments.RXR import RXR

from .CQU_I19_MEDICATION_ADMINISTRATION_OBSERVATION import CQU_I19_MEDICATION_ADMINISTRATION_OBSERVATION

_CQU_I19_MEDICATION_ADMINISTRATION_OBSERVATION = CQU_I19_MEDICATION_ADMINISTRATION_OBSERVATION
_RXA = RXA
_RXR = RXR


class CQU_I19_MEDICATION_ADMINISTRATION_DETAIL(HL7Group):
    """HL7 v2 CQU_I19.MEDICATION_ADMINISTRATION_DETAIL group.

    Attributes:
        RXA (List[RXA]): Pharmacy/Treatment Administration, required
        RXR (RXR): Pharmacy/Treatment Route, required
        MEDICATION_ADMINISTRATION_OBSERVATION (Optional[List[CQU_I19_MEDICATION_ADMINISTRATION_OBSERVATION]]): optional
    """

    group_name = 'CQU_I19.MEDICATION_ADMINISTRATION_DETAIL'
    version = '2.8.2'
    declared_members = (
        Member('RXA', _RXA, 1, 1, None, 'segment'),
        Member('RXR', _RXR, 2, 1, 1, 'segment'),
        Member('MEDICATION_ADMINISTRATION_OBSERVATION', _CQU_I19_MEDICATION_ADMINISTRATION_OBSERVATION, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('RXA', _RXA, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RXR', _RXR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('MEDICATION_ADMINISTRATION_OBSERVATION', _CQU_I19_MEDICATION_ADMINISTRATION_OBSERVATION, 3, 0, None, 'group')),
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

    MEDICATION_ADMINISTRATION_OBSERVATION: Optional[List[_CQU_I19_MEDICATION_ADMINISTRATION_OBSERVATION]] = Field(
        default=None,
        title="MEDICATION_ADMINISTRATION_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
