"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: SSR_U04
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.EQU import EQU
from ..segments.MSH import MSH
from ..segments.ROL import ROL
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.SSR_U04_SPECIMEN_CONTAINER import SSR_U04_SPECIMEN_CONTAINER

_EQU = EQU
_MSH = MSH
_ROL = ROL
_SFT = SFT
_SSR_U04_SPECIMEN_CONTAINER = SSR_U04_SPECIMEN_CONTAINER
_UAC = UAC


class SSR_U04(HL7Message):
    """SSR/ACK - specimen status request (S13.3.4).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        EQU (EQU): Equipment Detail, required
        SPECIMEN_CONTAINER (List[SSR_U04_SPECIMEN_CONTAINER]): required
        ROL (Optional[ROL]): Role, optional
    """

    structure_id = 'SSR_U04'
    version = '2.7.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('EQU', _EQU, 4, 1, 1, 'segment'),
        Member('SPECIMEN_CONTAINER', _SSR_U04_SPECIMEN_CONTAINER, 5, 1, None, 'group'),
        Member('ROL', _ROL, 6, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('EQU', _EQU, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('SPECIMEN_CONTAINER', _SSR_U04_SPECIMEN_CONTAINER, 5, 1, None, 'group')),
            Particle('member', (1, 6), 0, 1, member=Member('ROL', _ROL, 6, 0, 1, 'segment')),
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

    EQU: _EQU = Field(
        title="EQU",
        description="Equipment Detail",
    )

    SPECIMEN_CONTAINER: List[_SSR_U04_SPECIMEN_CONTAINER] = Field(
        min_length=1,
        title="SPECIMEN_CONTAINER",
    )

    ROL: Optional[_ROL] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
