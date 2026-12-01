"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: DSR_Q03
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.DSP import DSP
from ..segments.MSH import MSH
from ..segments.QRD import QRD
from ..segments.QRF import QRF

_DSC = DSC
_DSP = DSP
_MSH = MSH
_QRD = QRD
_QRF = QRF


class DSR_Q03(HL7Message):
    """HL7 v2 DSR_Q03 message.

    Attributes:
        MSH (MSH): MESSAGE HEADER, required
        QRD (QRD): QUERY DEFINITION, required
        QRF (Optional[QRF]): QUERY FILTER, optional
        DSP (List[DSP]): DISPLAY DATA, required
        DSC (DSC): CONTINUATION POINTER, required
    """

    structure_id = 'DSR_Q03'
    version = '2.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('QRD', _QRD, 2, 1, 1, 'segment'),
        Member('QRF', _QRF, 3, 0, 1, 'segment'),
        Member('DSP', _DSP, 4, 1, None, 'segment'),
        Member('DSC', _DSC, 5, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('QRD', _QRD, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('QRF', _QRF, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, None, member=Member('DSP', _DSP, 4, 1, None, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('DSC', _DSC, 5, 1, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MESSAGE HEADER",
    )

    QRD: _QRD = Field(
        title="QRD",
        description="QUERY DEFINITION",
    )

    QRF: Optional[_QRF] = Field(
        default=None,
        title="QRF",
        description="QUERY FILTER",
    )

    DSP: List[_DSP] = Field(
        min_length=1,
        title="DSP",
        description="DISPLAY DATA",
    )

    DSC: _DSC = Field(
        title="DSC",
        description="CONTINUATION POINTER",
    )

    model_config = ConfigDict(populate_by_name=True)
