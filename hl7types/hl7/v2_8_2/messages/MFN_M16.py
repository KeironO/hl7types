"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MFN_M16
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MFI import MFI
from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.MFN_M16_MATERIAL_ITEM_RECORD import MFN_M16_MATERIAL_ITEM_RECORD

_MFI = MFI
_MFN_M16_MATERIAL_ITEM_RECORD = MFN_M16_MATERIAL_ITEM_RECORD
_MSH = MSH
_SFT = SFT
_UAC = UAC


class MFN_M16(HL7Message):
    """MFN/MFK - Master File Notification Inventory Item Enhanced (S8.10.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        MFI (MFI): Master File Identification, required
        MATERIAL_ITEM_RECORD (List[MFN_M16_MATERIAL_ITEM_RECORD]): required
    """

    structure_id = 'MFN_M16'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('MFI', _MFI, 4, 1, 1, 'segment'),
        Member('MATERIAL_ITEM_RECORD', _MFN_M16_MATERIAL_ITEM_RECORD, 5, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('MFI', _MFI, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('MATERIAL_ITEM_RECORD', _MFN_M16_MATERIAL_ITEM_RECORD, 5, 1, None, 'group')),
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

    UAC: Optional[_UAC] = Field(
        default=None,
        title="UAC",
        description="User Authentication Credential Segment",
    )

    MFI: _MFI = Field(
        title="MFI",
        description="Master File Identification",
    )

    MATERIAL_ITEM_RECORD: List[_MFN_M16_MATERIAL_ITEM_RECORD] = Field(
        min_length=1,
        title="MATERIAL_ITEM_RECORD",
    )

    model_config = ConfigDict(populate_by_name=True)
