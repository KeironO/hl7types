"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: OPR_O38.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.ORC import ORC
from ..segments.PRT import PRT

_OBR = OBR
_ORC = ORC
_PRT = PRT


class OPR_O38_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 OPR_O38.OBSERVATION_REQUEST group.

    Attributes:
        ORC (ORC): Common Order, required
        OBR (OBR): Observation Request, required
        PRT (Optional[List[PRT]]): Participation Information, optional
    """

    group_name = 'OPR_O38.OBSERVATION_REQUEST'
    version = '2.7.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('OBR', _OBR, 2, 1, 1, 'segment'),
        Member('PRT', _PRT, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OBR', _OBR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRT', _PRT, 3, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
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

    model_config = ConfigDict(populate_by_name=True)
