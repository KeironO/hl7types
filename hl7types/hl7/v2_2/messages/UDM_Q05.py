"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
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
from ..segments.URD import URD
from ..segments.URS import URS

_DSC = DSC
_DSP = DSP
_MSH = MSH
_URD = URD
_URS = URS


class UDM_Q05(HL7Message):
    """HL7 v2 UDM_Q05 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        URD (URD): RESULTS/UPDATE DEFINITION, required
        URS (Optional[URS]): UNSOLICITED SELECTION, optional
        DSP (List[DSP]): DISPLAY DATA, required
        DSC (DSC): CONTINUATION POINTER, required
    """

    structure_id = 'UDM_Q05'
    version = '2.2'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('URD', _URD, 2, 1, 1, 'segment'),
        Member('URS', _URS, 3, 0, 1, 'segment'),
        Member('DSP', _DSP, 4, 1, None, 'segment'),
        Member('DSC', _DSC, 5, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('URD', _URD, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('URS', _URS, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('DSP', _DSP, 4, 1, None, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('DSC', _DSC, 5, 1, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MESSAGE HEADER",
    )

    URD: _URD = Field(
        title="URD",
        description="RESULTS/UPDATE DEFINITION",
    )

    URS: Optional[_URS] = Field(
        default=None,
        title="URS",
        description="UNSOLICITED SELECTION",
    )

    DSP: List[_DSP] = Field(
        min_length=1,
        title="DSP",
        description="DISPLAY DATA",
    )

    DSC: _DSC = Field(
        title="DSC",
        description="CONTINUATION POINTER",
    )

    model_config = ConfigDict(populate_by_name=True)
