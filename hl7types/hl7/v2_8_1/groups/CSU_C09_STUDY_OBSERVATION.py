"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CSU_C09.STUDY_OBSERVATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.OBX import OBX
from ..segments.PRT import PRT

from .CSU_C09_STUDY_OBSERVATION_ORDER import CSU_C09_STUDY_OBSERVATION_ORDER
from .CSU_C09_TIMING_QTY import CSU_C09_TIMING_QTY

_CSU_C09_STUDY_OBSERVATION_ORDER = CSU_C09_STUDY_OBSERVATION_ORDER
_CSU_C09_TIMING_QTY = CSU_C09_TIMING_QTY
_OBR = OBR
_OBX = OBX
_PRT = PRT


class CSU_C09_STUDY_OBSERVATION(HL7Group):
    """HL7 v2 CSU_C09.STUDY_OBSERVATION group.

    Attributes:
        STUDY_OBSERVATION_ORDER (Optional[CSU_C09_STUDY_OBSERVATION_ORDER]): optional
        OBR (OBR): Observation Request, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING_QTY (Optional[List[CSU_C09_TIMING_QTY]]): optional
        OBX (OBX): Observation/Result, required
    """

    group_name = 'CSU_C09.STUDY_OBSERVATION'
    version = '2.8.1'
    declared_members = (
        Member('STUDY_OBSERVATION_ORDER', _CSU_C09_STUDY_OBSERVATION_ORDER, 1, 0, 1, 'group'),
        Member('OBR', _OBR, 2, 1, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('TIMING_QTY', _CSU_C09_TIMING_QTY, 4, 0, None, 'group'),
        Member('OBX', _OBX, 5, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('STUDY_OBSERVATION_ORDER', _CSU_C09_STUDY_OBSERVATION_ORDER, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, 1, member=Member('OBR', _OBR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('TIMING_QTY', _CSU_C09_TIMING_QTY, 4, 0, None, 'group')),
            Particle('member', (1, 5), 1, 1, member=Member('OBX', _OBX, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('PRT', _PRT, 6, 0, None, 'segment')),
        )),
    )

    STUDY_OBSERVATION_ORDER: Optional[_CSU_C09_STUDY_OBSERVATION_ORDER] = Field(
        default=None,
        title="STUDY_OBSERVATION_ORDER",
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

    TIMING_QTY: Optional[List[_CSU_C09_TIMING_QTY]] = Field(
        default=None,
        title="TIMING_QTY",
    )

    OBX: _OBX = Field(
        title="OBX",
        description="Observation/Result",
    )

    model_config = ConfigDict(populate_by_name=True)
