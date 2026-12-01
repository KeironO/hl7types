"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ESR_U02
Type: Message
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EQU import EQU
from ..segments.MSH import MSH
from ..segments.ROL import ROL

_EQU = EQU
_MSH = MSH
_ROL = ROL


class ESR_U02(HL7Message):
    """ESR/ACK - Automated equipment status request (S13).

    Attributes:
        MSH (MSH): Message Header, required
        EQU (EQU): Equipment Detail, required
        ROL (Optional[ROL]): Role, optional
    """

    structure_id = 'ESR_U02'
    version = '2.4'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EQU', _EQU, 2, 1, 1, 'segment'),
        Member('ROL', _ROL, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EQU', _EQU, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ROL', _ROL, 3, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    EQU: _EQU = Field(
        title="EQU",
        description="Equipment Detail",
    )

    ROL: Optional[_ROL] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
