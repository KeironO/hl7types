"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: NMQ_N01.QRY_WITH_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.QRD import QRD
from ..segments.QRF import QRF

_QRD = QRD
_QRF = QRF


class NMQ_N01_QRY_WITH_DETAIL(HL7Group):
    """HL7 v2 NMQ_N01.QRY_WITH_DETAIL group.

    Attributes:
        QRD (QRD): QRD - original-style query definition segment, required
        QRF (Optional[QRF]): QRF - original style query filter segment, optional
    """

    group_name = 'NMQ_N01.QRY_WITH_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('QRD', _QRD, 1, 1, 1, 'segment'),
        Member('QRF', _QRF, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('QRD', _QRD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('QRF', _QRF, 2, 0, 1, 'segment')),
        )),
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

    model_config = ConfigDict(populate_by_name=True)
