"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MFN_Znn.MF_SITE_DEFINED
Type: Group
"""
from __future__ import annotations

from typing import Any
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE

_MFE = MFE


class MFN_Znn_MF_SITE_DEFINED(HL7Group):
    """HL7 v2 MFN_Znn.MF_SITE_DEFINED group.

    Attributes:
        MFE (MFE): Master File Entry, required
        anyhl7segment (Any): required
    """

    group_name = 'MFN_Znn.MF_SITE_DEFINED'
    version = '2.5.1'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('anyhl7segment', None, 2, 1, 1, 'wildcard'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('anyhl7segment', None, 2, 1, 1, 'wildcard')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    anyhl7segment: Any

    model_config = ConfigDict(populate_by_name=True)
