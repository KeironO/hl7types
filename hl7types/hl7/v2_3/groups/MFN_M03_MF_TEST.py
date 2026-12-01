"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: MFN_M03.MF_TEST
Type: Group
"""
from __future__ import annotations

from typing import Any
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE
from ..segments.OM1 import OM1

_MFE = MFE
_OM1 = OM1


class MFN_M03_MF_TEST(HL7Group):
    """HL7 v2 MFN_M03.MF_TEST group.

    Attributes:
        MFE (MFE): Master file entry segment, required
        OM1 (OM1): General - fields that apply to most observations, required
        anyhl7segment (Any): required
    """

    group_name = 'MFN_M03.MF_TEST'
    version = '2.3'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('OM1', _OM1, 2, 1, 1, 'segment'),
        Member('anyhl7segment', None, 3, 1, 1, 'wildcard'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OM1', _OM1, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('anyhl7segment', None, 3, 1, 1, 'wildcard')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master file entry segment",
    )

    OM1: _OM1 = Field(
        title="OM1",
        description="General - fields that apply to most observations",
    )

    anyhl7segment: Any

    model_config = ConfigDict(populate_by_name=True)
