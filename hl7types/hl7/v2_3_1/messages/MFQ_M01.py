"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: MFQ_M01
Type: Message
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.MSH import MSH
from ..segments.QRD import QRD
from ..segments.QRF import QRF

_DSC = DSC
_MSH = MSH
_QRD = QRD
_QRF = QRF


class MFQ_M01(HL7Message):
    """MFN/MFK - Master file not otherwise specified (for backward compatibility only).

    Attributes:
        MSH (MSH): MSH - message header segment, required
        QRD (QRD): QRD - original-style query definition segment, required
        QRF (Optional[QRF]): QRF - original style query filter segment, optional
        DSC (Optional[DSC]): DSC - Continuation pointer segment, optional
    """

    structure_id = 'MFQ_M01'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('QRD', _QRD, 2, 1, 1, 'segment'),
        Member('QRF', _QRF, 3, 0, 1, 'segment'),
        Member('DSC', _DSC, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('QRD', _QRD, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('QRF', _QRF, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('DSC', _DSC, 4, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    QRD: _QRD = Field(
        title="QRD",
        description="QRD - original-style query definition segment",
    )

    QRF: Optional[_QRF] = Field(
        default=None,
        title="QRF",
        description="QRF - original style query filter segment",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="DSC - Continuation pointer segment",
    )

    model_config = ConfigDict(populate_by_name=True)
