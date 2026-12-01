"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORL_O43.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR
from ..segments.PRT import PRT

_OBR = OBR
_PRT = PRT


class ORL_O43_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 ORL_O43.OBSERVATION_REQUEST group.

    Attributes:
        OBR (OBR): Observation Request, required
        PRT (Optional[List[PRT]]): Participation Information, optional
    """

    group_name = 'ORL_O43.OBSERVATION_REQUEST'
    version = '2.8.2'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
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

    model_config = ConfigDict(populate_by_name=True)
