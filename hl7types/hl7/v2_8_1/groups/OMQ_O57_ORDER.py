"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMQ_O57.ORDER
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
from ..segments.OBX import OBX
from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.TXA import TXA

from .OMQ_O57_OBSERVATION import OMQ_O57_OBSERVATION
from .OMQ_O57_ORDER_DOCUMENT import OMQ_O57_ORDER_DOCUMENT
from .OMQ_O57_PRIOR_RESULT import OMQ_O57_PRIOR_RESULT

_BLG = BLG
_CTD = CTD
_CTI = CTI
_DG1 = DG1
_FT1 = FT1
_OBX = OBX
_OMQ_O57_OBSERVATION = OMQ_O57_OBSERVATION
_OMQ_O57_ORDER_DOCUMENT = OMQ_O57_ORDER_DOCUMENT
_OMQ_O57_PRIOR_RESULT = OMQ_O57_PRIOR_RESULT
_ORC = ORC
_PRT = PRT
_TXA = TXA


class OMQ_O57_ORDER(HL7Group):
    """HL7 v2 OMQ_O57.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        OBX (OBX): Observation/Result, required
        TXA (TXA): Transcription Document Header, required
        CTD (Optional[CTD]): Contact Data, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        ORDER_DOCUMENT (Optional[List[OMQ_O57_ORDER_DOCUMENT]]): optional
        OBSERVATION (Optional[List[OMQ_O57_OBSERVATION]]): optional
        PRIOR_RESULT (Optional[List[OMQ_O57_PRIOR_RESULT]]): optional
        FT1 (Optional[List[FT1]]): Financial Transaction, optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
        BLG (Optional[BLG]): Billing, optional
    """

    group_name = 'OMQ_O57.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('OBX', _OBX, 3, 1, 1, 'segment'),
        Member('TXA', _TXA, 4, 1, 1, 'segment'),
        Member('CTD', _CTD, 5, 0, 1, 'segment'),
        Member('DG1', _DG1, 6, 0, None, 'segment'),
        Member('ORDER_DOCUMENT', _OMQ_O57_ORDER_DOCUMENT, 7, 0, None, 'group'),
        Member('OBSERVATION', _OMQ_O57_OBSERVATION, 8, 0, None, 'group'),
        Member('PRIOR_RESULT', _OMQ_O57_PRIOR_RESULT, 9, 0, None, 'group'),
        Member('FT1', _FT1, 10, 0, None, 'segment'),
        Member('CTI', _CTI, 11, 0, None, 'segment'),
        Member('BLG', _BLG, 12, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('OBX', _OBX, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PRT', _PRT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('TXA', _TXA, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('CTD', _CTD, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('DG1', _DG1, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('ORDER_DOCUMENT', _OMQ_O57_ORDER_DOCUMENT, 8, 0, None, 'group')),
            Particle('member', (1, 9), 0, None, member=Member('OBSERVATION', _OMQ_O57_OBSERVATION, 9, 0, None, 'group')),
            Particle('member', (1, 10), 0, None, member=Member('PRIOR_RESULT', _OMQ_O57_PRIOR_RESULT, 10, 0, None, 'group')),
            Particle('member', (1, 11), 0, None, member=Member('FT1', _FT1, 11, 0, None, 'segment')),
            Particle('member', (1, 12), 0, None, member=Member('CTI', _CTI, 12, 0, None, 'segment')),
            Particle('member', (1, 13), 0, 1, member=Member('BLG', _BLG, 13, 0, 1, 'segment')),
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

    OBX: _OBX = Field(
        title="OBX",
        description="Observation/Result",
    )

    TXA: _TXA = Field(
        title="TXA",
        description="Transcription Document Header",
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

    ORDER_DOCUMENT: Optional[List[_OMQ_O57_ORDER_DOCUMENT]] = Field(
        default=None,
        title="ORDER_DOCUMENT",
    )

    OBSERVATION: Optional[List[_OMQ_O57_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    PRIOR_RESULT: Optional[List[_OMQ_O57_PRIOR_RESULT]] = Field(
        default=None,
        title="PRIOR_RESULT",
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
