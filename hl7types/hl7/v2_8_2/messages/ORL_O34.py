"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORL_O34
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.ORL_O34_RESPONSE import ORL_O34_RESPONSE

_ERR = ERR
_MSA = MSA
_MSH = MSH
_NTE = NTE
_ORL_O34_RESPONSE = ORL_O34_RESPONSE
_SFT = SFT
_UAC = UAC


class ORL_O34(HL7Message):
    """ORL - Laboratory order response message to a multiple order related to single sp (S4.4.11.1).

    Attributes:
        MSH (MSH): Message Header, required
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[List[ERR]]): Error, optional
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        RESPONSE (Optional[ORL_O34_RESPONSE]): optional
    """

    structure_id = 'ORL_O34'
    version = '2.8.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, None, 'segment'),
        Member('SFT', _SFT, 4, 0, None, 'segment'),
        Member('UAC', _UAC, 5, 0, 1, 'segment'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
        Member('RESPONSE', _ORL_O34_RESPONSE, 7, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ERR', _ERR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('SFT', _SFT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('UAC', _UAC, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('RESPONSE', _ORL_O34_RESPONSE, 7, 0, 1, 'group')),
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

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    RESPONSE: Optional[_ORL_O34_RESPONSE] = Field(
        default=None,
        title="RESPONSE",
    )

    model_config = ConfigDict(populate_by_name=True)
