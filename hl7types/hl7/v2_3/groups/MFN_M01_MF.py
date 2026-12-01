"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: MFN_M01.MF
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE

_MFE = MFE


class MFN_M01_MF(HL7Group):
    """HL7 v2 MFN_M01.MF group.

    Attributes:
        MFE (MFE): Master file entry segment, required
    """

    group_name = 'MFN_M01.MF'
    version = '2.3'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master file entry segment",
    )

    model_config = ConfigDict(populate_by_name=True)
