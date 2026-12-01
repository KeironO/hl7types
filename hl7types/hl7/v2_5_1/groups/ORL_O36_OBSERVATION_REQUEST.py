"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORL_O36.OBSERVATION_REQUEST
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR

_OBR = OBR


class ORL_O36_OBSERVATION_REQUEST(HL7Group):
    """HL7 v2 ORL_O36.OBSERVATION_REQUEST group.

    Attributes:
        OBR (OBR): Observation Request, required
    """

    group_name = 'ORL_O36.OBSERVATION_REQUEST'
    version = '2.5.1'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    model_config = ConfigDict(populate_by_name=True)
