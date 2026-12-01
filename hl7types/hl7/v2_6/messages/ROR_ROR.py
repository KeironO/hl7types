"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: ROR_ROR
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.ROR_ROR_DEFINITION import ROR_ROR_DEFINITION

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_ROR_ROR_DEFINITION = ROR_ROR_DEFINITION
_SFT = SFT
_UAC = UAC


class ROR_ROR(HL7Message):
    """ROR - Pharmacy prescription order query response (S4.13.15).

    Attributes:
        MSH (MSH): Message Header, required
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[List[ERR]]): Error, optional
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        DEFINITION (List[ROR_ROR_DEFINITION]): required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'ROR_ROR'
    version = '2.6'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, None, 'segment'),
        Member('SFT', _SFT, 4, 0, None, 'segment'),
        Member('UAC', _UAC, 5, 0, 1, 'segment'),
        Member('DEFINITION', _ROR_ROR_DEFINITION, 6, 1, None, 'group'),
        Member('DSC', _DSC, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ERR', _ERR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('SFT', _SFT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('UAC', _UAC, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('DEFINITION', _ROR_ROR_DEFINITION, 6, 1, None, 'group')),
            Particle('member', (1, 7), 0, 1, member=Member('DSC', _DSC, 7, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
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

    DEFINITION: List[_ROR_ROR_DEFINITION] = Field(
        min_length=1,
        title="DEFINITION",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
