"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RGR_RGR.DEFINITION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.QRD import QRD
from ..segments.QRF import QRF

from .RGR_RGR_ORDER import RGR_RGR_ORDER
from .RGR_RGR_PATIENT import RGR_RGR_PATIENT

_QRD = QRD
_QRF = QRF
_RGR_RGR_ORDER = RGR_RGR_ORDER
_RGR_RGR_PATIENT = RGR_RGR_PATIENT


class RGR_RGR_DEFINITION(HL7Group):
    """HL7 v2 RGR_RGR.DEFINITION group.

    Attributes:
        QRD (QRD): QRD - original-style query definition segment, required
        QRF (Optional[QRF]): QRF - original style query filter segment, optional
        PATIENT (Optional[RGR_RGR_PATIENT]): optional
        ORDER (List[RGR_RGR_ORDER]): required
    """

    group_name = 'RGR_RGR.DEFINITION'
    version = '2.3.1'
    declared_members = (
        Member('QRD', _QRD, 1, 1, 1, 'segment'),
        Member('QRF', _QRF, 2, 0, 1, 'segment'),
        Member('PATIENT', _RGR_RGR_PATIENT, 3, 0, 1, 'group'),
        Member('ORDER', _RGR_RGR_ORDER, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('QRD', _QRD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('QRF', _QRF, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PATIENT', _RGR_RGR_PATIENT, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('ORDER', _RGR_RGR_ORDER, 4, 1, None, 'group')),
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

    PATIENT: Optional[_RGR_RGR_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_RGR_RGR_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
