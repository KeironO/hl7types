"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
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

from ..groups.ROR_ROR_DEFINITION import ROR_ROR_DEFINITION

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_ROR_ROR_DEFINITION = ROR_ROR_DEFINITION


class ROR_ROR(HL7Message):
    """ROR - Pharmacy prescription order query response.

    Attributes:
        MSH (MSH): Message header segment, required
        MSA (MSA): Message acknowledgement segment, required
        ERR (Optional[ERR]): Error segment, optional
        DEFINITION (List[ROR_ROR_DEFINITION]): required
        DSC (Optional[DSC]): Continuation pointer segment, optional
    """

    structure_id = 'ROR_ROR'
    version = '2.3'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, 1, 'segment'),
        Member('DEFINITION', _ROR_ROR_DEFINITION, 4, 1, None, 'group'),
        Member('DSC', _DSC, 5, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ERR', _ERR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('DEFINITION', _ROR_ROR_DEFINITION, 4, 1, None, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('DSC', _DSC, 5, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message header segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="Message acknowledgement segment",
    )

    ERR: Optional[_ERR] = Field(
        default=None,
        title="ERR",
        description="Error segment",
    )

    DEFINITION: List[_ROR_ROR_DEFINITION] = Field(
        min_length=1,
        title="DEFINITION",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation pointer segment",
    )

    model_config = ConfigDict(populate_by_name=True)
