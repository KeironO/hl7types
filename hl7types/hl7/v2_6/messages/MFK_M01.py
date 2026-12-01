"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: MFK_M01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ERR import ERR
from ..segments.MFA import MFA
from ..segments.MFI import MFI
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC

_ERR = ERR
_MFA = MFA
_MFI = MFI
_MSA = MSA
_MSH = MSH
_SFT = SFT
_UAC = UAC


class MFK_M01(HL7Message):
    """MFN/MFK - Master file not otherwise specified (for backward compatibility only) (S8.10.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[List[ERR]]): Error, optional
        MFI (MFI): Master File Identification, required
        MFA (Optional[List[MFA]]): Master File Acknowledgment, optional
    """

    structure_id = 'MFK_M01'
    version = '2.6'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('MSA', _MSA, 4, 1, 1, 'segment'),
        Member('ERR', _ERR, 5, 0, None, 'segment'),
        Member('MFI', _MFI, 6, 1, 1, 'segment'),
        Member('MFA', _MFA, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('MSA', _MSA, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('ERR', _ERR, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('MFI', _MFI, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('MFA', _MFA, 7, 0, None, 'segment')),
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

    MSA: _MSA = Field(
        title="MSA",
        description="Message Acknowledgment",
    )

    ERR: Optional[List[_ERR]] = Field(
        default=None,
        title="ERR",
        description="Error",
    )

    MFI: _MFI = Field(
        title="MFI",
        description="Master File Identification",
    )

    MFA: Optional[List[_MFA]] = Field(
        default=None,
        title="MFA",
        description="Master File Acknowledgment",
    )

    model_config = ConfigDict(populate_by_name=True)
