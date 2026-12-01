"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: DOC_T12
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.ERR import ERR
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.QAK import QAK
from ..segments.QRD import QRD

from ..groups.DOC_T12_EVNPIDPV1TXAOBX_SUPPGRP import DOC_T12_EVNPIDPV1TXAOBX_SUPPGRP

_DOC_T12_EVNPIDPV1TXAOBX_SUPPGRP = DOC_T12_EVNPIDPV1TXAOBX_SUPPGRP
_DSC = DSC
_ERR = ERR
_MSA = MSA
_MSH = MSH
_QAK = QAK
_QRD = QRD


class DOC_T12(HL7Message):
    """QRY/DOC - Document query (S9.8.1).

    Attributes:
        MSH (MSH): Message Header, required
        MSA (MSA): Message Acknowledgment, required
        ERR (Optional[ERR]): Error, optional
        QAK (Optional[QAK]): Query Acknowledgment, optional
        QRD (QRD): Original-Style Query Definition, required
        EVNPIDPV1TXAOBX_SUPPGRP (List[DOC_T12_EVNPIDPV1TXAOBX_SUPPGRP]): required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'DOC_T12'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('ERR', _ERR, 3, 0, 1, 'segment'),
        Member('QAK', _QAK, 4, 0, 1, 'segment'),
        Member('QRD', _QRD, 5, 1, 1, 'segment'),
        Member('EVNPIDPV1TXAOBX_SUPPGRP', _DOC_T12_EVNPIDPV1TXAOBX_SUPPGRP, 6, 1, None, 'group'),
        Member('DSC', _DSC, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('ERR', _ERR, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('QAK', _QAK, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('QRD', _QRD, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('EVNPIDPV1TXAOBX_SUPPGRP', _DOC_T12_EVNPIDPV1TXAOBX_SUPPGRP, 6, 1, None, 'group')),
            Particle('member', (1, 7), 0, 1, member=Member('DSC', _DSC, 7, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="Message Acknowledgment",
    )

    ERR: Optional[_ERR] = Field(
        default=None,
        title="ERR",
        description="Error",
    )

    QAK: Optional[_QAK] = Field(
        default=None,
        title="QAK",
        description="Query Acknowledgment",
    )

    QRD: _QRD = Field(
        title="QRD",
        description="Original-Style Query Definition",
    )

    EVNPIDPV1TXAOBX_SUPPGRP: List[_DOC_T12_EVNPIDPV1TXAOBX_SUPPGRP] = Field(
        min_length=1,
        title="EVNPIDPV1TXAOBX_SUPPGRP",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
