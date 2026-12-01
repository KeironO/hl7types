"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: QBP_E22
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.SFT import SFT
from ..segments.UAC import UAC

from ..groups.QBP_E22_QUERY import QBP_E22_QUERY

_MSH = MSH
_QBP_E22_QUERY = QBP_E22_QUERY
_SFT = SFT
_UAC = UAC


class QBP_E22(HL7Message):
    """Authorization Request Status (S15.3.7).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[List[UAC]]): User Authentication Credential Segment, optional
        QUERY (QBP_E22_QUERY): required
    """

    structure_id = 'QBP_E22'
    version = '2.7.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, None, 'segment'),
        Member('QUERY', _QBP_E22_QUERY, 4, 1, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('UAC', _UAC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('QUERY', _QBP_E22_QUERY, 4, 1, 1, 'group')),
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

    UAC: Optional[List[_UAC]] = Field(
        default=None,
        title="UAC",
        description="User Authentication Credential Segment",
    )

    QUERY: _QBP_E22_QUERY = Field(
        title="QUERY",
    )

    model_config = ConfigDict(populate_by_name=True)
