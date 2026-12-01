"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: MFN_M08.MF_TEST_NUMERIC
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE
from ..segments.OM1 import OM1

from .MFN_M08_MF_NUMERIC_OBSERVATION import MFN_M08_MF_NUMERIC_OBSERVATION

_MFE = MFE
_MFN_M08_MF_NUMERIC_OBSERVATION = MFN_M08_MF_NUMERIC_OBSERVATION
_OM1 = OM1


class MFN_M08_MF_TEST_NUMERIC(HL7Group):
    """HL7 v2 MFN_M08.MF_TEST_NUMERIC group.

    Attributes:
        MFE (MFE): MFE - master file entry segment, required
        OM1 (Optional[OM1]): OM1 - general segment (fields that apply to most observations), optional
        MF_NUMERIC_OBSERVATION (Optional[MFN_M08_MF_NUMERIC_OBSERVATION]): optional
    """

    group_name = 'MFN_M08.MF_TEST_NUMERIC'
    version = '2.3.1'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('OM1', _OM1, 2, 0, 1, 'segment'),
        Member('MF_NUMERIC_OBSERVATION', _MFN_M08_MF_NUMERIC_OBSERVATION, 3, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('OM1', _OM1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('MF_NUMERIC_OBSERVATION', _MFN_M08_MF_NUMERIC_OBSERVATION, 3, 0, 1, 'group')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="MFE - master file entry segment",
    )

    OM1: Optional[_OM1] = Field(
        default=None,
        title="OM1",
        description=(
            "OM1 - general segment (fields that apply to most observations)"
        ),
    )

    MF_NUMERIC_OBSERVATION: Optional[_MFN_M08_MF_NUMERIC_OBSERVATION] = Field(
        default=None,
        title="MF_NUMERIC_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
