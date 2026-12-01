"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OUL_R24.ORDER_DOCUMENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBX import OBX
from ..segments.PRT import PRT
from ..segments.TXA import TXA

_OBX = OBX
_PRT = PRT
_TXA = TXA


class OUL_R24_ORDER_DOCUMENT(HL7Group):
    """HL7 v2 OUL_R24.ORDER_DOCUMENT group.

    Attributes:
        OBX (OBX): Observation/Result, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TXA (TXA): Transcription Document Header, required
    """

    group_name = 'OUL_R24.ORDER_DOCUMENT'
    version = '2.8.1'
    declared_members = (
        Member('OBX', _OBX, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TXA', _TXA, 3, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBX', _OBX, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('TXA', _TXA, 3, 1, 1, 'segment')),
        )),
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

    TXA: _TXA = Field(
        title="TXA",
        description="Transcription Document Header",
    )

    model_config = ConfigDict(populate_by_name=True)
