"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: EAC_U07
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.CNS import CNS
from ..segments.ECD import ECD
from ..segments.EQU import EQU
from ..segments.MSH import MSH
from ..segments.ROL import ROL
from ..segments.SAC import SAC

_CNS = CNS
_ECD = ECD
_EQU = EQU
_MSH = MSH
_ROL = ROL
_SAC = SAC


class EAC_U07(HL7Message):
    """EAC/ACK - Automated equipment command (S13).

    Attributes:
        MSH (MSH): Message Header, required
        EQU (EQU): Equipment Detail, required
        ECD (List[ECD]): Equipment Command, required
        SAC (Optional[SAC]): Specimen and container detail, optional
        CNS (Optional[CNS]): Clear Notification, optional
        ROL (Optional[ROL]): Role, optional
    """

    structure_id = 'EAC_U07'
    version = '2.4'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('EQU', _EQU, 2, 1, 1, 'segment'),
        Member('ECD', _ECD, 3, 1, None, 'segment'),
        Member('SAC', _SAC, 4, 0, 1, 'segment'),
        Member('CNS', _CNS, 5, 0, 1, 'segment'),
        Member('ROL', _ROL, 6, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('EQU', _EQU, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('ECD', _ECD, 3, 1, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('SAC', _SAC, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('CNS', _CNS, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('ROL', _ROL, 6, 0, 1, 'segment')),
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

    ECD: List[_ECD] = Field(
        min_length=1,
        title="ECD",
        description="Equipment Command",
    )

    SAC: Optional[_SAC] = Field(
        default=None,
        title="SAC",
        description="Specimen and container detail",
    )

    CNS: Optional[_CNS] = Field(
        default=None,
        title="CNS",
        description="Clear Notification",
    )

    ROL: Optional[_ROL] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
