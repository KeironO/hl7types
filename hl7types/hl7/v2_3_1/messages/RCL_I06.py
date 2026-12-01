"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RCL_I06
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.AL1 import AL1
from ..segments.DG1 import DG1
from ..segments.DRG import DRG
from ..segments.DSC import DSC
from ..segments.DSP import DSP
from ..segments.MSA import MSA
from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.PID import PID
from ..segments.QRD import QRD
from ..segments.QRF import QRF

from ..groups.RCL_I06_PROVIDER import RCL_I06_PROVIDER

_AL1 = AL1
_DG1 = DG1
_DRG = DRG
_DSC = DSC
_DSP = DSP
_MSA = MSA
_MSH = MSH
_NTE = NTE
_PID = PID
_QRD = QRD
_QRF = QRF
_RCL_I06_PROVIDER = RCL_I06_PROVIDER


class RCL_I06(HL7Message):
    """RQC/RCL - Request/receipt of clinical data listing.

    Attributes:
        MSH (MSH): MSH - message header segment, required
        MSA (MSA): MSA - message acknowledgment segment, required
        QRD (QRD): QRD - original-style query definition segment, required
        QRF (Optional[QRF]): QRF - original style query filter segment, optional
        PROVIDER (List[RCL_I06_PROVIDER]): required
        PID (PID): PID - patient identification segment, required
        DG1 (Optional[List[DG1]]): DG1 - diagnosis segment, optional
        DRG (Optional[List[DRG]]): DRG - diagnosis related group segment, optional
        AL1 (Optional[List[AL1]]): AL1 - patient allergy information segment, optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        DSP (Optional[List[DSP]]): DSP - display data segment, optional
        DSC (Optional[DSC]): DSC - Continuation pointer segment, optional
    """

    structure_id = 'RCL_I06'
    version = '2.3.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('MSA', _MSA, 2, 1, 1, 'segment'),
        Member('QRD', _QRD, 3, 1, 1, 'segment'),
        Member('QRF', _QRF, 4, 0, 1, 'segment'),
        Member('PROVIDER', _RCL_I06_PROVIDER, 5, 1, None, 'group'),
        Member('PID', _PID, 6, 1, 1, 'segment'),
        Member('DG1', _DG1, 7, 0, None, 'segment'),
        Member('DRG', _DRG, 8, 0, None, 'segment'),
        Member('AL1', _AL1, 9, 0, None, 'segment'),
        Member('NTE', _NTE, 10, 0, None, 'segment'),
        Member('DSP', _DSP, 11, 0, None, 'segment'),
        Member('DSC', _DSC, 12, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('MSA', _MSA, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('QRD', _QRD, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('QRF', _QRF, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('PROVIDER', _RCL_I06_PROVIDER, 5, 1, None, 'group')),
            Particle('member', (1, 6), 1, 1, member=Member('PID', _PID, 6, 1, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('DG1', _DG1, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('DRG', _DRG, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('AL1', _AL1, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('NTE', _NTE, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('DSP', _DSP, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, 1, member=Member('DSC', _DSC, 12, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="MSH - message header segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="MSA - message acknowledgment segment",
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

    PROVIDER: List[_RCL_I06_PROVIDER] = Field(
        min_length=1,
        title="PROVIDER",
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="DG1 - diagnosis segment",
    )

    DRG: Optional[List[_DRG]] = Field(
        default=None,
        title="DRG",
        description="DRG - diagnosis related group segment",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="AL1 - patient allergy information segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    DSP: Optional[List[_DSP]] = Field(
        default=None,
        title="DSP",
        description="DSP - display data segment",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="DSC - Continuation pointer segment",
    )

    model_config = ConfigDict(populate_by_name=True)
