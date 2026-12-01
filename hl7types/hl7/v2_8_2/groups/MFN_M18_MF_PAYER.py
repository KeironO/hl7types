"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MFN_M18.MF_PAYER
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE

from .MFN_M18_PAYER_MF_ENTRY import MFN_M18_PAYER_MF_ENTRY

_MFE = MFE
_MFN_M18_PAYER_MF_ENTRY = MFN_M18_PAYER_MF_ENTRY


class MFN_M18_MF_PAYER(HL7Group):
    """HL7 v2 MFN_M18.MF_PAYER group.

    Attributes:
        MFE (MFE): Master File Entry, required
        PAYER_MF_ENTRY (List[MFN_M18_PAYER_MF_ENTRY]): required
    """

    group_name = 'MFN_M18.MF_PAYER'
    version = '2.8.2'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('PAYER_MF_ENTRY', _MFN_M18_PAYER_MF_ENTRY, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('PAYER_MF_ENTRY', _MFN_M18_PAYER_MF_ENTRY, 2, 1, None, 'group')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    PAYER_MF_ENTRY: List[_MFN_M18_PAYER_MF_ENTRY] = Field(
        min_length=1,
        title="PAYER_MF_ENTRY",
    )

    model_config = ConfigDict(populate_by_name=True)
