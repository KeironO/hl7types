"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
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
from ..segments.URD import URD
from ..segments.URS import URS

_DSC = DSC
_DSP = DSP
_MSH = MSH
_SFT = SFT
_URD = URD
_URS = URS


class UDM_Q05(HL7Message):
    """HL7 v2 UDM_Q05 message.

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        URD (URD): Results/update Definition, required
        URS (Optional[URS]): Unsolicited Selection, optional
        DSP (List[DSP]): Display Data, required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'UDM_Q05'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('URD', _URD, 3, 1, 1, 'segment'),
        Member('URS', _URS, 4, 0, 1, 'segment'),
        Member('DSP', _DSP, 5, 1, None, 'segment'),
        Member('DSC', _DSC, 6, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('URD', _URD, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('URS', _URS, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('DSP', _DSP, 5, 1, None, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('DSC', _DSC, 6, 0, 1, 'segment')),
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

    URD: _URD = Field(
        title="URD",
        description="Results/update Definition",
    )

    URS: Optional[_URS] = Field(
        default=None,
        title="URS",
        description="Unsolicited Selection",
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
