"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OMG_O19.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BLG import BLG
from ..segments.CTD import CTD
from ..segments.CTI import CTI
from ..segments.DG1 import DG1
from ..segments.FT1 import FT1
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.SGH import SGH
from ..segments.SGT import SGT

from .OMG_O19_OBSERVATION import OMG_O19_OBSERVATION
from .OMG_O19_PRIOR_RESULT import OMG_O19_PRIOR_RESULT
from .OMG_O19_SPECIMEN import OMG_O19_SPECIMEN
from .OMG_O19_TIMING import OMG_O19_TIMING

_BLG = BLG
_CTD = CTD
_CTI = CTI
_DG1 = DG1
_FT1 = FT1
_NTE = NTE
_OBR = OBR
_OMG_O19_OBSERVATION = OMG_O19_OBSERVATION
_OMG_O19_PRIOR_RESULT = OMG_O19_PRIOR_RESULT
_OMG_O19_SPECIMEN = OMG_O19_SPECIMEN
_OMG_O19_TIMING = OMG_O19_TIMING
_ORC = ORC
_PRT = PRT
_SGH = SGH
_SGT = SGT


class OMG_O19_ORDER(HL7Group):
    """HL7 v2 OMG_O19.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[OMG_O19_TIMING]]): optional
        OBR (OBR): Observation Request, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        CTD (Optional[CTD]): Contact Data, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        OBSERVATION (Optional[List[OMG_O19_OBSERVATION]]): optional
        SPECIMEN (Optional[List[OMG_O19_SPECIMEN]]): optional
        SGH (Optional[SGH]): Segment Group Header, optional
        PRIOR_RESULT (Optional[List[OMG_O19_PRIOR_RESULT]]): optional
        SGT (Optional[SGT]): Segment Group Trailer, optional
        FT1 (Optional[List[FT1]]): Financial Transaction, optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
        BLG (Optional[BLG]): Billing, optional
    """

    group_name = 'OMG_O19.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _OMG_O19_TIMING, 3, 0, None, 'group'),
        Member('OBR', _OBR, 4, 1, 1, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('CTD', _CTD, 6, 0, 1, 'segment'),
        Member('DG1', _DG1, 7, 0, None, 'segment'),
        Member('OBSERVATION', _OMG_O19_OBSERVATION, 8, 0, None, 'group'),
        Member('SPECIMEN', _OMG_O19_SPECIMEN, 9, 0, None, 'group'),
        Member('SGH', _SGH, 10, 0, 1, 'segment'),
        Member('PRIOR_RESULT', _OMG_O19_PRIOR_RESULT, 11, 0, None, 'group'),
        Member('SGT', _SGT, 12, 0, 1, 'segment'),
        Member('FT1', _FT1, 13, 0, None, 'segment'),
        Member('CTI', _CTI, 14, 0, None, 'segment'),
        Member('BLG', _BLG, 15, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _OMG_O19_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, 1, member=Member('OBR', _OBR, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRT', _PRT, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, 1, member=Member('CTD', _CTD, 7, 0, 1, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('DG1', _DG1, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('OBSERVATION', _OMG_O19_OBSERVATION, 9, 0, None, 'group')),
            Particle('member', (1, 10), 0, None, member=Member('SPECIMEN', _OMG_O19_SPECIMEN, 10, 0, None, 'group')),
            Particle('member', (1, 11), 0, 1, member=Member('SGH', _SGH, 11, 0, 1, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('PRIOR_RESULT', _OMG_O19_PRIOR_RESULT, 12, 0, None, 'group')),
            Particle('member', (1, 13), 0, 1, member=Member('SGT', _SGT, 13, 0, 1, 'segment')),
            Particle('member', (1, 14), 0, None, member=Member('FT1', _FT1, 14, 0, None, 'segment')),
            Particle('member', (1, 15), 0, None, member=Member('CTI', _CTI, 15, 0, None, 'segment')),
            Particle('member', (1, 16), 0, 1, member=Member('BLG', _BLG, 16, 0, 1, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    TIMING: Optional[List[_OMG_O19_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    CTD: Optional[_CTD] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    OBSERVATION: Optional[List[_OMG_O19_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    SPECIMEN: Optional[List[_OMG_O19_SPECIMEN]] = Field(
        default=None,
        title="SPECIMEN",
    )

    SGH: Optional[_SGH] = Field(
        default=None,
        title="SGH",
        description="Segment Group Header",
    )

    PRIOR_RESULT: Optional[List[_OMG_O19_PRIOR_RESULT]] = Field(
        default=None,
        title="PRIOR_RESULT",
    )

    SGT: Optional[_SGT] = Field(
        default=None,
        title="SGT",
        description="Segment Group Trailer",
    )

    FT1: Optional[List[_FT1]] = Field(
        default=None,
        title="FT1",
        description="Financial Transaction",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    BLG: Optional[_BLG] = Field(
        default=None,
        title="BLG",
        description="Billing",
    )

    model_config = ConfigDict(populate_by_name=True)
