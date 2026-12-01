"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RSP_E03.QUERY_ACK
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.QAK import QAK
from ..segments.QPD import QPD

from .RSP_E03_INVOICE_PROCESSING_RESULTS_INFO import RSP_E03_INVOICE_PROCESSING_RESULTS_INFO

_QAK = QAK
_QPD = QPD
_RSP_E03_INVOICE_PROCESSING_RESULTS_INFO = RSP_E03_INVOICE_PROCESSING_RESULTS_INFO


class RSP_E03_QUERY_ACK(HL7Group):
    """HL7 v2 RSP_E03.QUERY_ACK group.

    Attributes:
        QAK (Optional[QAK]): Query Acknowledgment, optional
        QPD (Optional[QPD]): Query Parameter Definition, optional
        INVOICE_PROCESSING_RESULTS_INFO (Optional[List[RSP_E03_INVOICE_PROCESSING_RESULTS_INFO]]): optional
    """

    group_name = 'RSP_E03.QUERY_ACK'
    version = '2.7.1'
    declared_members = (
        Member('QAK', _QAK, 1, 0, 1, 'segment'),
        Member('QPD', _QPD, 2, 0, 1, 'segment'),
        Member('INVOICE_PROCESSING_RESULTS_INFO', _RSP_E03_INVOICE_PROCESSING_RESULTS_INFO, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('QAK', _QAK, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('QPD', _QPD, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('INVOICE_PROCESSING_RESULTS_INFO', _RSP_E03_INVOICE_PROCESSING_RESULTS_INFO, 3, 0, None, 'group')),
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

    INVOICE_PROCESSING_RESULTS_INFO: Optional[List[_RSP_E03_INVOICE_PROCESSING_RESULTS_INFO]] = Field(
        default=None,
        title="INVOICE_PROCESSING_RESULTS_INFO",
    )

    model_config = ConfigDict(populate_by_name=True)
