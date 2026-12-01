"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ORG_O20.OBSERVATION_GROUP
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OBR import OBR

_OBR = OBR


class ORG_O20_OBSERVATION_GROUP(HL7Group):
    """HL7 v2 ORG_O20.OBSERVATION_GROUP group.

    Attributes:
        OBR (OBR): Observation Request, required
    """

    group_name = 'ORG_O20.OBSERVATION_GROUP'
    version = '2.8.1'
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
