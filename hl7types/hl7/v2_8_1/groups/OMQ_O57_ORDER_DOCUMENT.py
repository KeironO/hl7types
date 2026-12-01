"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMQ_O57.ORDER_DOCUMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBX import OBX
from ..segments.PRT import PRT
from ..segments.SGH import SGH
from ..segments.SGT import SGT
from ..segments.TXA import TXA

_NTE = NTE
_OBX = OBX
_PRT = PRT
_SGH = SGH
_SGT = SGT
_TXA = TXA


class OMQ_O57_ORDER_DOCUMENT(HL7Group):
    """HL7 v2 OMQ_O57.ORDER_DOCUMENT group.

    Attributes:
        SGH (SGH): Segment Group Header, required
        OBX (OBX): Observation/Result, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TXA (Optional[TXA]): Transcription Document Header, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        SGT (SGT): Segment Group Trailer, required
    """

    group_name = 'OMQ_O57.ORDER_DOCUMENT'
    version = '2.8.1'
    declared_members = (
        Member('SGH', _SGH, 1, 1, 1, 'segment'),
        Member('OBX', _OBX, 2, 1, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('TXA', _TXA, 4, 0, 1, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
        Member('SGT', _SGT, 6, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SGH', _SGH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OBX', _OBX, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('TXA', _TXA, 4, 0, 1, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 1, 1, member=Member('SGT', _SGT, 6, 1, 1, 'segment')),
        )),
    )

    SGH: _SGH = Field(
        title="SGH",
        description="Segment Group Header",
    )

    OBX: _OBX = Field(
        title="OBX",
        description="Observation/Result",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    TXA: Optional[_TXA] = Field(
        default=None,
        title="TXA",
        description="Transcription Document Header",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    SGT: _SGT = Field(
        title="SGT",
        description="Segment Group Trailer",
    )

    model_config = ConfigDict(populate_by_name=True)
