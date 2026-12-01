"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: QCN_J01
Type: Message
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.MSH import MSH
from ..segments.QID import QID

_MSH = MSH
_QID = QID


class QCN_J01(HL7Message):
    """QCN/ACK - Cancel query/acknowledge message (S5).

    Attributes:
        MSH (MSH): Message Header, required
        QID (QID): Query Identification, required
    """

    structure_id = 'QCN_J01'
    version = '2.4'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('QID', _QID, 2, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('QID', _QID, 2, 1, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    QID: _QID = Field(
        title="QID",
        description="Query Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
