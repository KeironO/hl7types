"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MFN_M18.PAYER_MF_ENTRY
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PM1 import PM1

from .MFN_M18_PAYER_MF_COVERAGE import MFN_M18_PAYER_MF_COVERAGE

_MFN_M18_PAYER_MF_COVERAGE = MFN_M18_PAYER_MF_COVERAGE
_PM1 = PM1


class MFN_M18_PAYER_MF_ENTRY(HL7Group):
    """HL7 v2 MFN_M18.PAYER_MF_ENTRY group.

    Attributes:
        PM1 (PM1): Payer Master File, required
        PAYER_MF_COVERAGE (List[MFN_M18_PAYER_MF_COVERAGE]): required
    """

    group_name = 'MFN_M18.PAYER_MF_ENTRY'
    version = '2.8.2'
    declared_members = (
        Member('PM1', _PM1, 1, 1, 1, 'segment'),
        Member('PAYER_MF_COVERAGE', _MFN_M18_PAYER_MF_COVERAGE, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PM1', _PM1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PAYER_MF_COVERAGE', _MFN_M18_PAYER_MF_COVERAGE, 2, 1, None, 'group')),
        )),
    )

    PM1: _PM1 = Field(
        title="PM1",
        description="Payer Master File",
    )

    PAYER_MF_COVERAGE: List[_MFN_M18_PAYER_MF_COVERAGE] = Field(
        min_length=1,
        title="PAYER_MF_COVERAGE",
    )

    model_config = ConfigDict(populate_by_name=True)
