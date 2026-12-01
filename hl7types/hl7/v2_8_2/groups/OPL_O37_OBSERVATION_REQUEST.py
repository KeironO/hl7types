"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OPL_O37.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.DG1 import DG1
from ..segments.OBR import OBR
from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.TCD import TCD

from .OPL_O37_ORDER_RELATED_OBSERVATION import OPL_O37_ORDER_RELATED_OBSERVATION
from .OPL_O37_TIMING import OPL_O37_TIMING

_DG1 = DG1
_OBR = OBR
_OPL_O37_ORDER_RELATED_OBSERVATION = OPL_O37_ORDER_RELATED_OBSERVATION
_OPL_O37_TIMING = OPL_O37_TIMING
_ORC = ORC
_PRT = PRT
_TCD = TCD


class OPL_O37_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 OPL_O37.OBSERVATION_REQUEST group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        OBR (OBR): Observation Request, required
        TIMING (Optional[List[OPL_O37_TIMING]]): optional
        TCD (Optional[TCD]): Test Code Detail, optional
        DG1 (Optional[List[DG1]]): Diagnosis, optional
        ORDER_RELATED_OBSERVATION (Optional[List[OPL_O37_ORDER_RELATED_OBSERVATION]]): optional
    """

    group_name = 'OPL_O37.OBSERVATION_REQUEST'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('OBR', _OBR, 3, 1, 1, 'segment'),
        Member('TIMING', _OPL_O37_TIMING, 4, 0, None, 'group'),
        Member('TCD', _TCD, 5, 0, 1, 'segment'),
        Member('DG1', _DG1, 6, 0, None, 'segment'),
        Member('ORDER_RELATED_OBSERVATION', _OPL_O37_ORDER_RELATED_OBSERVATION, 7, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('OBR', _OBR, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PRT', _PRT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('TIMING', _OPL_O37_TIMING, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, 1, member=Member('TCD', _TCD, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('DG1', _DG1, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('ORDER_RELATED_OBSERVATION', _OPL_O37_ORDER_RELATED_OBSERVATION, 8, 0, None, 'group')),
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

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    TIMING: Optional[List[_OPL_O37_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    TCD: Optional[_TCD] = Field(
        default=None,
        title="TCD",
        description="Test Code Detail",
    )

    DG1: Optional[List[_DG1]] = Field(
        default=None,
        title="DG1",
        description="Diagnosis",
    )

    ORDER_RELATED_OBSERVATION: Optional[List[_OPL_O37_ORDER_RELATED_OBSERVATION]] = Field(
        default=None,
        title="ORDER_RELATED_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
