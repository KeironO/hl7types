"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: QVR_Q17
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.MSH import MSH
from ..segments.QPD import QPD
from ..segments.RCP import RCP
from ..segments.SFT import SFT

from ..groups.QVR_Q17_QBP import QVR_Q17_QBP

_DSC = DSC
_MSH = MSH
_QPD = QPD
_QVR_Q17_QBP = QVR_Q17_QBP
_RCP = RCP
_SFT = SFT


class QVR_Q17(HL7Message):
    """QVR - Query for previous events (S5.4.5).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        QPD (QPD): Query Parameter Definition, required
        QBP (Optional[QVR_Q17_QBP]): optional
        RCP (RCP): Response Control Parameter, required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'QVR_Q17'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('QPD', _QPD, 3, 1, 1, 'segment'),
        Member('QBP', _QVR_Q17_QBP, 4, 0, 1, 'group'),
        Member('RCP', _RCP, 5, 1, 1, 'segment'),
        Member('DSC', _DSC, 6, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('QPD', _QPD, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('QBP', _QVR_Q17_QBP, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('RCP', _RCP, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('DSC', _DSC, 6, 0, 1, 'segment')),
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

    QPD: _QPD = Field(
        title="QPD",
        description="Query Parameter Definition",
    )

    QBP: Optional[_QVR_Q17_QBP] = Field(
        default=None,
        title="QBP",
    )

    RCP: _RCP = Field(
        title="RCP",
        description="Response Control Parameter",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
