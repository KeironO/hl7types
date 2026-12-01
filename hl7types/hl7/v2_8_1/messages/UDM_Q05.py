"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: UDM_Q05
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.DSP import DSP
from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC
from ..segments.URD import URD
from ..segments.URS import URS

_DSC = DSC
_DSP = DSP
_MSH = MSH
_SFT = SFT
_UAC = UAC
_URD = URD
_URS = URS


class UDM_Q05(HL7Message):
    """UDM/ACK - Unsolicited display update message (S5.10.1.1).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        URD (URD): deprecated, required
        URS (Optional[URS]): deprecated, optional
        DSP (List[DSP]): Display Data, required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'UDM_Q05'
    version = '2.8.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('URD', _URD, 4, 1, 1, 'segment'),
        Member('URS', _URS, 5, 0, 1, 'segment'),
        Member('DSP', _DSP, 6, 1, None, 'segment'),
        Member('DSC', _DSC, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('URD', _URD, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('URS', _URS, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('DSP', _DSP, 6, 1, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('DSC', _DSC, 7, 0, 1, 'segment')),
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

    URD: _URD = Field(
        title="URD",
        description="deprecated",
    )

    URS: Optional[_URS] = Field(
        default=None,
        title="URS",
        description="deprecated",
    )

    DSP: List[_DSP] = Field(
        min_length=1,
        title="DSP",
        description="Display Data",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
