"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_E03.QUERY_ACK_IPR
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.IPR import IPR
from ..segments.QAK import QAK
from ..segments.QPD import QPD

_IPR = IPR
_QAK = QAK
_QPD = QPD


class RSP_E03_QUERY_ACK_IPR(HL7Group):
    """HL7 v2 RSP_E03.QUERY_ACK_IPR group.

    Attributes:
        QAK (Optional[QAK]): Query Acknowledgment, optional
        QPD (Optional[QPD]): Query Parameter Definition, optional
        IPR (Optional[List[IPR]]): Invoice Processing Results, optional
    """

    group_name = 'RSP_E03.QUERY_ACK_IPR'
    version = '2.8.1'
    declared_members = (
        Member('QAK', _QAK, 1, 0, 1, 'segment'),
        Member('QPD', _QPD, 2, 0, 1, 'segment'),
        Member('IPR', _IPR, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('QAK', _QAK, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('QPD', _QPD, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('IPR', _IPR, 3, 0, None, 'segment')),
        )),
    )

    QAK: Optional[_QAK] = Field(
        default=None,
        title="QAK",
        description="Query Acknowledgment",
    )

    QPD: Optional[_QPD] = Field(
        default=None,
        title="QPD",
        description="Query Parameter Definition",
    )

    IPR: Optional[List[_IPR]] = Field(
        default=None,
        title="IPR",
        description="Invoice Processing Results",
    )

    model_config = ConfigDict(populate_by_name=True)
