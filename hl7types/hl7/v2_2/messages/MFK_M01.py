"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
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

_ERR = ERR
_MFA = MFA
_MFI = MFI
_MSA = MSA
_MSH = MSH


class MFK_M01(HL7Message):
    """HL7 v2 MFK_M01 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        MSA (MSA): MESSAGE ACKNOWLEDGMENT, required
        ERR (Optional[ERR]): ERROR, optional
        MFI (MFI): MASTER FILE IDENTIFICATION, required
        MFA (Optional[List[MFA]]): MASTER FILE ACKNOWLEDGEMENT, optional
    """

    structure_id = 'MFK_M01'
    version = '2.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, 1, 'segment'),
        Member('MFI', _MFI, 4, 1, 1, 'segment'),
        Member('MFA', _MFA, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ERR', _ERR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('MFI', _MFI, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('MFA', _MFA, 5, 0, None, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MESSAGE HEADER",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="MESSAGE ACKNOWLEDGMENT",
    )

    ERR: Optional[_ERR] = Field(
        default=None,
        title="ERR",
        description="ERROR",
    )

    MFI: _MFI = Field(
        title="MFI",
        description="MASTER FILE IDENTIFICATION",
    )

    MFA: Optional[List[_MFA]] = Field(
        default=None,
        title="MFA",
        description="MASTER FILE ACKNOWLEDGEMENT",
    )

    model_config = ConfigDict(populate_by_name=True)
