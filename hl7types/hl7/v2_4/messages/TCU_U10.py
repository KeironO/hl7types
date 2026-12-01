"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: TCU_U10
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EQU import EQU
from ..segments.MSH import MSH
from ..segments.ROL import ROL
from ..segments.TCC import TCC

_EQU = EQU
_MSH = MSH
_ROL = ROL
_TCC = TCC


class TCU_U10(HL7Message):
    """TCU/ACK - Automated equipment test code settings update (S13).

    Attributes:
        MSH (MSH): Message Header, required
        EQU (EQU): Equipment Detail, required
        TCC (List[TCC]): Test Code Configuration, required
        ROL (Optional[ROL]): Role, optional
    """

    structure_id = 'TCU_U10'
    version = '2.4'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EQU', _EQU, 2, 1, 1, 'segment'),
        Member('TCC', _TCC, 3, 1, None, 'segment'),
        Member('ROL', _ROL, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EQU', _EQU, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('TCC', _TCC, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('ROL', _ROL, 4, 0, 1, 'segment')),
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

    TCC: List[_TCC] = Field(
        min_length=1,
        title="TCC",
        description="Test Code Configuration",
    )

    ROL: Optional[_ROL] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
