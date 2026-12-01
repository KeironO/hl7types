"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: MFN_M06
Type: Message
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MFI import MFI
from ..segments.MSH import MSH

from ..groups.MFN_M06_MF_CDM import MFN_M06_MF_CDM

_MFI = MFI
_MFN_M06_MF_CDM = MFN_M06_MF_CDM
_MSH = MSH


class MFN_M06(HL7Message):
    """MFN/MFK - Clinical study master file.

    Attributes:
        MSH (MSH): Message header segment, required
        MFI (MFI): Master file identification segment, required
        MF_CDM (List[MFN_M06_MF_CDM]): required
    """

    structure_id = 'MFN_M06'
    version = '2.3'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MFI', _MFI, 2, 1, 1, 'segment'),
        Member('MF_CDM', _MFN_M06_MF_CDM, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MFI', _MFI, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('MF_CDM', _MFN_M06_MF_CDM, 3, 1, None, 'group')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message header segment",
    )

    MFI: _MFI = Field(
        title="MFI",
        description="Master file identification segment",
    )

    MF_CDM: List[_MFN_M06_MF_CDM] = Field(
        min_length=1,
        title="MF_CDM",
    )

    model_config = ConfigDict(populate_by_name=True)
