"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: OPL_O37.ORDER_PRIOR
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .OPL_O37_OBSERVATION_RESULT_GROUP import OPL_O37_OBSERVATION_RESULT_GROUP
from .OPL_O37_TIMING import OPL_O37_TIMING

_OBR = OBR
_OPL_O37_OBSERVATION_RESULT_GROUP = OPL_O37_OBSERVATION_RESULT_GROUP
_OPL_O37_TIMING = OPL_O37_TIMING
_ORC = ORC
_PRT = PRT


class OPL_O37_ORDER_PRIOR(HL7Group):
    """HL7 v2 OPL_O37.ORDER_PRIOR group.

    Attributes:
        OBR (OBR): Observation Request, required
        ORC (Optional[ORC]): Common Order, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[OPL_O37_TIMING]): optional
        OBSERVATION_RESULT_GROUP (List[OPL_O37_OBSERVATION_RESULT_GROUP]): required
    """

    group_name = 'OPL_O37.ORDER_PRIOR'
    version = '2.8.2'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('ORC', _ORC, 2, 0, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
        Member('TIMING', _OPL_O37_TIMING, 4, 0, 1, 'group'),
        Member('OBSERVATION_RESULT_GROUP', _OPL_O37_OBSERVATION_RESULT_GROUP, 5, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORC', _ORC, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('TIMING', _OPL_O37_TIMING, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 1, None, member=Member('OBSERVATION_RESULT_GROUP', _OPL_O37_OBSERVATION_RESULT_GROUP, 5, 1, None, 'group')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="Common Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    TIMING: Optional[_OPL_O37_TIMING] = Field(
        default=None,
        title="TIMING",
    )

    OBSERVATION_RESULT_GROUP: List[_OPL_O37_OBSERVATION_RESULT_GROUP] = Field(
        min_length=1,
        title="OBSERVATION_RESULT_GROUP",
    )

    model_config = ConfigDict(populate_by_name=True)
