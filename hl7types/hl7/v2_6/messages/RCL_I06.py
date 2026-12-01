"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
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
from ..segments.SFT import SFT
from ..segments.UAC import UAC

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
_SFT = SFT
_UAC = UAC


class RCL_I06(HL7Message):
    """RQC/RCL - Request/receipt of clinical data listing (S11.3.6).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        UAC (Optional[UAC]): User Authentication Credential Segment, optional
        MSA (MSA): Message Acknowledgment, required
        QRD (QRD): Original-Style Query Definition, required
        QRF (Optional[QRF]): Original style query filter, optional
        PROVIDER (List[RCL_I06_PROVIDER]): required
        PID (PID): Patient Identification, required
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        DRG (Optional[List[DRG]]): Diagnosis Related Group, optional
        AL1 (Optional[List[AL1]]): Patient Allergy Information, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        DSP (Optional[List[DSP]]): Display Data, optional
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'RCL_I06'
    version = '2.6'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('UAC', _UAC, 3, 0, 1, 'segment'),
        Member('MSA', _MSA, 4, 1, 1, 'segment'),
        Member('QRD', _QRD, 5, 1, 1, 'segment'),
        Member('QRF', _QRF, 6, 0, 1, 'segment'),
        Member('PROVIDER', _RCL_I06_PROVIDER, 7, 1, None, 'group'),
        Member('PID', _PID, 8, 1, 1, 'segment'),
        Member('DG1', _DG1, 9, 0, None, 'segment'),
        Member('DRG', _DRG, 10, 0, None, 'segment'),
        Member('AL1', _AL1, 11, 0, None, 'segment'),
        Member('NTE', _NTE, 12, 0, None, 'segment'),
        Member('DSP', _DSP, 13, 0, None, 'segment'),
        Member('DSC', _DSC, 14, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('UAC', _UAC, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('MSA', _MSA, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('QRD', _QRD, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('QRF', _QRF, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 1, None, member=Member('PROVIDER', _RCL_I06_PROVIDER, 7, 1, None, 'group')),
            Particle('member', (1, 8), 1, 1, member=Member('PID', _PID, 8, 1, 1, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('DG1', _DG1, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('DRG', _DRG, 10, 0, None, 'segment')),
            Particle('member', (1, 11), 0, None, member=Member('AL1', _AL1, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('NTE', _NTE, 12, 0, None, 'segment')),
            Particle('member', (1, 13), 0, None, member=Member('DSP', _DSP, 13, 0, None, 'segment')),
            Particle('member', (1, 14), 0, 1, member=Member('DSC', _DSC, 14, 0, 1, 'segment')),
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

    UAC: Optional[_UAC] = Field(
        default=None,
        title="UAC",
        description="User Authentication Credential Segment",
    )

    MSA: _MSA = Field(
        title="MSA",
        description="Message Acknowledgment",
    )

    QRD: _QRD = Field(
        title="QRD",
        description="Original-Style Query Definition",
    )

    QRF: Optional[_QRF] = Field(
        default=None,
        title="QRF",
        description="Original style query filter",
    )

    PROVIDER: List[_RCL_I06_PROVIDER] = Field(
        min_length=1,
        title="PROVIDER",
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    DRG: Optional[List[_DRG]] = Field(
        default=None,
        title="DRG",
        description="Diagnosis Related Group",
    )

    AL1: Optional[List[_AL1]] = Field(
        default=None,
        title="AL1",
        description="Patient Allergy Information",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    DSP: Optional[List[_DSP]] = Field(
        default=None,
        title="DSP",
        description="Display Data",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
