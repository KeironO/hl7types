"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: QBP_Z73
Type: Message
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.QPD import QPD
from ..segments.RCP import RCP

_MSH = MSH
_QPD = QPD
_RCP = RCP


class QBP_Z73(HL7Message):
    """Information about Phone Calls (S15).

    Attributes:
        MSH (MSH): Message Header, required
        QPD (QPD): Query Parameter Definition, required
        RCP (RCP): Response Control Parameter, required
    """

    structure_id = 'QBP_Z73'
    version = '2.4'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('QPD', _QPD, 2, 1, 1, 'segment'),
        Member('RCP', _RCP, 3, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('QPD', _QPD, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('RCP', _RCP, 3, 1, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    QPD: _QPD = Field(
        title="QPD",
        description="Query Parameter Definition",
    )

    RCP: _RCP = Field(
        title="RCP",
        description="Response Control Parameter",
    )

    model_config = ConfigDict(populate_by_name=True)
