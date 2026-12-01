"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RQQ_Q09
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.ERQ import ERQ
from ..segments.MSH import MSH
from ..segments.SFT import SFT

_DSC = DSC
_ERQ = ERQ
_MSH = MSH
_SFT = SFT


class RQQ_Q09(HL7Message):
    """HL7 v2 RQQ_Q09 message.

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        ERQ (ERQ): Event replay query, required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'RQQ_Q09'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('ERQ', _ERQ, 3, 1, 1, 'segment'),
        Member('DSC', _DSC, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('ERQ', _ERQ, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('DSC', _DSC, 4, 0, 1, 'segment')),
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

    ERQ: _ERQ = Field(
        title="ERQ",
        description="Event replay query",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
