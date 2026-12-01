"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: MFN_M01
Type: Message
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MFI import MFI
from ..segments.MSH import MSH

from ..groups.MFN_M01_MF import MFN_M01_MF

_MFI = MFI
_MFN_M01_MF = MFN_M01_MF
_MSH = MSH


class MFN_M01(HL7Message):
    """MFN/MFK - Master file not otherwise specified (for backward compatibility only).

    Attributes:
        MSH (MSH): MSH - message header segment, required
        MFI (MFI): MFI - master file identification segment, required
        MF (List[MFN_M01_MF]): required
    """

    structure_id = 'MFN_M01'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MFI', _MFI, 2, 1, 1, 'segment'),
        Member('MF', _MFN_M01_MF, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MFI', _MFI, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('MF', _MFN_M01_MF, 3, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    MFI: _MFI = Field(
        title="MFI",
        description="MFI - master file identification segment",
    )

    MF: List[_MFN_M01_MF] = Field(
        min_length=1,
        title="MF",
    )

    model_config = ConfigDict(populate_by_name=True)
