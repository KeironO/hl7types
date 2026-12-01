"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SPQ_Q08
Type: Message
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.MSH import MSH
from ..segments.RDF import RDF
from ..segments.SPR import SPR

_DSC = DSC
_MSH = MSH
_RDF = RDF
_SPR = SPR


class SPQ_Q08(HL7Message):
    """SPQ - Stored procedure request.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        SPR (SPR): SPR - stored procedure request definition segment, required
        RDF (Optional[RDF]): RDF - table row definition segment, optional
        DSC (Optional[DSC]): DSC - Continuation pointer segment, optional
    """

    structure_id = 'SPQ_Q08'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SPR', _SPR, 2, 1, 1, 'segment'),
        Member('RDF', _RDF, 3, 0, 1, 'segment'),
        Member('DSC', _DSC, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('SPR', _SPR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('RDF', _RDF, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('DSC', _DSC, 4, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    SPR: _SPR = Field(
        title="SPR",
        description="SPR - stored procedure request definition segment",
    )

    RDF: Optional[_RDF] = Field(
        default=None,
        title="RDF",
        description="RDF - table row definition segment",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="DSC - Continuation pointer segment",
    )

    model_config = ConfigDict(populate_by_name=True)
