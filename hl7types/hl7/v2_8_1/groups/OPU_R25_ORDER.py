"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OPU_R25.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.PRT import PRT

from .OPU_R25_COMMON_ORDER import OPU_R25_COMMON_ORDER
from .OPU_R25_RESULT import OPU_R25_RESULT
from .OPU_R25_TIMING_QTY import OPU_R25_TIMING_QTY

_NTE = NTE
_OBR = OBR
_OPU_R25_COMMON_ORDER = OPU_R25_COMMON_ORDER
_OPU_R25_RESULT = OPU_R25_RESULT
_OPU_R25_TIMING_QTY = OPU_R25_TIMING_QTY
_PRT = PRT


class OPU_R25_ORDER(HL7Group):
    """HL7 v2 OPU_R25.ORDER group.

    Attributes:
        OBR (OBR): Observation Request, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        COMMON_ORDER (Optional[OPU_R25_COMMON_ORDER]): optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        TIMING_QTY (Optional[List[OPU_R25_TIMING_QTY]]): optional
        RESULT (List[OPU_R25_RESULT]): required
    """

    group_name = 'OPU_R25.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('COMMON_ORDER', _OPU_R25_COMMON_ORDER, 3, 0, 1, 'group'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('TIMING_QTY', _OPU_R25_TIMING_QTY, 5, 0, None, 'group'),
        Member('RESULT', _OPU_R25_RESULT, 6, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('COMMON_ORDER', _OPU_R25_COMMON_ORDER, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('TIMING_QTY', _OPU_R25_TIMING_QTY, 5, 0, None, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('RESULT', _OPU_R25_RESULT, 6, 1, None, 'group')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    COMMON_ORDER: Optional[_OPU_R25_COMMON_ORDER] = Field(
        default=None,
        title="COMMON_ORDER",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    TIMING_QTY: Optional[List[_OPU_R25_TIMING_QTY]] = Field(
        default=None,
        title="TIMING_QTY",
    )

    RESULT: List[_OPU_R25_RESULT] = Field(
        min_length=1,
        title="RESULT",
    )

    model_config = ConfigDict(populate_by_name=True)
