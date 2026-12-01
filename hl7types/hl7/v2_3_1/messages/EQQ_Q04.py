"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: EQQ_Q04
Type: Message
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.EQL import EQL
from ..segments.MSH import MSH

_DSC = DSC
_EQL = EQL
_MSH = MSH


class EQQ_Q04(HL7Message):
    """EQQ - Embedded query language query.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        EQL (EQL): EQL - embedded query language segment, required
        DSC (Optional[DSC]): DSC - Continuation pointer segment, optional
    """

    structure_id = 'EQQ_Q04'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EQL', _EQL, 2, 1, 1, 'segment'),
        Member('DSC', _DSC, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EQL', _EQL, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('DSC', _DSC, 3, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    EQL: _EQL = Field(
        title="EQL",
        description="EQL - embedded query language segment",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="DSC - Continuation pointer segment",
    )

    model_config = ConfigDict(populate_by_name=True)
