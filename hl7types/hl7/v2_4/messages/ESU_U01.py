"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ESU_U01
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EQU import EQU
from ..segments.ISD import ISD
from ..segments.MSH import MSH
from ..segments.ROL import ROL

_EQU = EQU
_ISD = ISD
_MSH = MSH
_ROL = ROL


class ESU_U01(HL7Message):
    """ESU/ACK - Automated equipment status update (S13).

    Attributes:
        MSH (MSH): Message Header, required
        EQU (EQU): Equipment Detail, required
        ISD (Optional[List[ISD]]): Interaction Status Detail, optional
        ROL (Optional[ROL]): Role, optional
    """

    structure_id = 'ESU_U01'
    version = '2.4'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EQU', _EQU, 2, 1, 1, 'segment'),
        Member('ISD', _ISD, 3, 0, None, 'segment'),
        Member('ROL', _ROL, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EQU', _EQU, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ISD', _ISD, 3, 0, None, 'segment')),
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

    ISD: Optional[List[_ISD]] = Field(
        default=None,
        title="ISD",
        description="Interaction Status Detail",
    )

    ROL: Optional[_ROL] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
