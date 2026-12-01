"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: ORF_R04.QUERY_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PID import PID
from ..segments.QRD import QRD
from ..segments.QRF import QRF

_NTE = NTE
_PID = PID
_QRD = QRD
_QRF = QRF


class ORF_R04_QUERY_RESPONSE(HL7Group):
    """HL7 v2 ORF_R04.QUERY_RESPONSE group.

    Attributes:
        QRD (QRD): QUERY DEFINITION, required
        QRF (Optional[QRF]): QUERY FILTER, optional
        PID (Optional[PID]): PATIENT IDENTIFICATION, optional
        NTE (Optional[List[NTE]]): NOTES AND COMMENTS, optional
    """

    group_name = 'ORF_R04.QUERY_RESPONSE'
    version = '2.2'
    declared_members = (
        Member('QRD', _QRD, 1, 1, 1, 'segment'),
        Member('QRF', _QRF, 2, 0, 1, 'segment'),
        Member('PID', _PID, 3, 0, 1, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('QRD', _QRD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('QRF', _QRF, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PID', _PID, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
        )),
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

    PID: Optional[_PID] = Field(
        default=None,
        title="PID",
        description="PATIENT IDENTIFICATION",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NOTES AND COMMENTS",
    )

    model_config = ConfigDict(populate_by_name=True)
