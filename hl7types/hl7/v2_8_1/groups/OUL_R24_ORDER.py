"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OUL_R24.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.PRT import PRT

from .OUL_R24_COMMON_ORDER import OUL_R24_COMMON_ORDER
from .OUL_R24_RESULT import OUL_R24_RESULT
from .OUL_R24_SPECIMEN import OUL_R24_SPECIMEN
from .OUL_R24_TIMING_QTY import OUL_R24_TIMING_QTY

_CTI = CTI
_NTE = NTE
_OBR = OBR
_OUL_R24_COMMON_ORDER = OUL_R24_COMMON_ORDER
_OUL_R24_RESULT = OUL_R24_RESULT
_OUL_R24_SPECIMEN = OUL_R24_SPECIMEN
_OUL_R24_TIMING_QTY = OUL_R24_TIMING_QTY
_PRT = PRT


class OUL_R24_ORDER(HL7Group):
    """HL7 v2 OUL_R24.ORDER group.

    Attributes:
        OBR (OBR): Observation Request, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        COMMON_ORDER (Optional[OUL_R24_COMMON_ORDER]): optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        TIMING_QTY (Optional[List[OUL_R24_TIMING_QTY]]): optional
        SPECIMEN (Optional[List[OUL_R24_SPECIMEN]]): optional
        RESULT (Optional[List[OUL_R24_RESULT]]): optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'OUL_R24.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('COMMON_ORDER', _OUL_R24_COMMON_ORDER, 3, 0, 1, 'group'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
        Member('TIMING_QTY', _OUL_R24_TIMING_QTY, 5, 0, None, 'group'),
        Member('SPECIMEN', _OUL_R24_SPECIMEN, 6, 0, None, 'group'),
        Member('RESULT', _OUL_R24_RESULT, 7, 0, None, 'group'),
        Member('CTI', _CTI, 8, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('COMMON_ORDER', _OUL_R24_COMMON_ORDER, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('TIMING_QTY', _OUL_R24_TIMING_QTY, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('SPECIMEN', _OUL_R24_SPECIMEN, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('RESULT', _OUL_R24_RESULT, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, None, member=Member('CTI', _CTI, 8, 0, None, 'segment')),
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

    COMMON_ORDER: Optional[_OUL_R24_COMMON_ORDER] = Field(
        default=None,
        title="COMMON_ORDER",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    TIMING_QTY: Optional[List[_OUL_R24_TIMING_QTY]] = Field(
        default=None,
        title="TIMING_QTY",
    )

    SPECIMEN: Optional[List[_OUL_R24_SPECIMEN]] = Field(
        default=None,
        title="SPECIMEN",
    )

    RESULT: Optional[List[_OUL_R24_RESULT]] = Field(
        default=None,
        title="RESULT",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
