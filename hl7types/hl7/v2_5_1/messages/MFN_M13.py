"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MFN_M13
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MFE import MFE
from ..segments.MFI import MFI
from ..segments.MSH import MSH
from ..segments.SFT import SFT

_MFE = MFE
_MFI = MFI
_MSH = MSH
_SFT = SFT


class MFN_M13(HL7Message):
    """MFN/MFK - Master file notification - general (S8.10.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        MFI (MFI): Master File Identification, required
        MFE (List[MFE]): Master File Entry, required
    """

    structure_id = 'MFN_M13'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('MFI', _MFI, 3, 1, 1, 'segment'),
        Member('MFE', _MFE, 4, 1, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('MFI', _MFI, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('MFE', _MFE, 4, 1, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SFT: Optional[List[_SFT]] = Field(
        default=None,
        title="SFT",
        description="Software Segment",
    )

    MFI: _MFI = Field(
        title="MFI",
        description="Master File Identification",
    )

    MFE: List[_MFE] = Field(
        min_length=1,
        title="MFE",
        description="Master File Entry",
    )

    model_config = ConfigDict(populate_by_name=True)
