"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RTB_Z74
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
from ..segments.QAK import QAK
from ..segments.QPD import QPD
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.RTB_Z74_ROW_DEFINITION import RTB_Z74_ROW_DEFINITION

_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_QAK = QAK
_QPD = QPD
_RTB_Z74_ROW_DEFINITION = RTB_Z74_ROW_DEFINITION
_SFT = SFT
_UAC = UAC


class RTB_Z74(HL7Message):
    """Information about Phone Calls (Response) (S4.5.2).

    Attributes:
        MSH (MSH): Message Header, required
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[List[ERR]]): Error, optional
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        QAK (QAK): Query Acknowledgment, required
        QPD (QPD): Query Parameter Definition, required
        ROW_DEFINITION (Optional[RTB_Z74_ROW_DEFINITION]): optional
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'RTB_Z74'
    version = '2.7.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, None, 'segment'),
        Member('SFT', _SFT, 4, 0, None, 'segment'),
        Member('UAC', _UAC, 5, 0, 1, 'segment'),
        Member('QAK', _QAK, 6, 1, 1, 'segment'),
        Member('QPD', _QPD, 7, 1, 1, 'segment'),
        Member('ROW_DEFINITION', _RTB_Z74_ROW_DEFINITION, 8, 0, 1, 'group'),
        Member('DSC', _DSC, 9, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ERR', _ERR, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('SFT', _SFT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('UAC', _UAC, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('QAK', _QAK, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 1, 1, member=Member('QPD', _QPD, 7, 1, 1, 'segment')),
            Particle('member', (1, 8), 0, 1, member=Member('ROW_DEFINITION', _RTB_Z74_ROW_DEFINITION, 8, 0, 1, 'group')),
            Particle('member', (1, 9), 0, 1, member=Member('DSC', _DSC, 9, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="Message Acknowledgment",
    )

    ERR: Optional[List[_ERR]] = Field(
        default=None,
        title="ERR",
        description="Error",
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

    QAK: _QAK = Field(
        title="QAK",
        description="Query Acknowledgment",
    )

    QPD: _QPD = Field(
        title="QPD",
        description="Query Parameter Definition",
    )

    ROW_DEFINITION: Optional[_RTB_Z74_ROW_DEFINITION] = Field(
        default=None,
        title="ROW_DEFINITION",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
