"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: MFN_M10.MF_TEST_BATTERIES
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .MFN_M10_MF_TEST_BATT_DETAIL import MFN_M10_MF_TEST_BATT_DETAIL

_MFN_M10_MF_TEST_BATT_DETAIL = MFN_M10_MF_TEST_BATT_DETAIL


class MFN_M10_MF_TEST_BATTERIES(HL7Group):
    """HL7 v2 MFN_M10.MF_TEST_BATTERIES group.

    Attributes:
        MF_TEST_BATT_DETAIL (Optional[MFN_M10_MF_TEST_BATT_DETAIL]): optional
    """

    group_name = 'MFN_M10.MF_TEST_BATTERIES'
    version = '2.3'
    declared_members = (
        Member('MF_TEST_BATT_DETAIL', _MFN_M10_MF_TEST_BATT_DETAIL, 1, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('MF_TEST_BATT_DETAIL', _MFN_M10_MF_TEST_BATT_DETAIL, 1, 0, 1, 'group')),
        )),
    )

    MF_TEST_BATT_DETAIL: Optional[_MFN_M10_MF_TEST_BATT_DETAIL] = Field(
        default=None,
        title="MF_TEST_BATT_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
