"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCR_I16.RESOURCE_OBJECT
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AIG import AIG
from ..segments.AIL import AIL
from ..segments.AIP import AIP
from ..segments.AIS import AIS

_AIG = AIG
_AIL = AIL
_AIP = AIP
_AIS = AIS


class CCR_I16_RESOURCE_OBJECT(HL7Group):
    """HL7 v2 CCR_I16.RESOURCE_OBJECT group.

    Attributes:
        AIS (Optional[AIS]): Appointment Information, optional
        AIG (Optional[AIG]): Appointment Information - General Resource, optional
        AIL (Optional[AIL]): Appointment Information - Location Resource, optional
        AIP (Optional[AIP]): Appointment Information - Personnel Resource, optional
    """

    group_name = 'CCR_I16.RESOURCE_OBJECT'
    version = '2.7.1'
    declared_members = (
        Member('AIS', _AIS, 1, 0, 1, 'segment'),
        Member('AIG', _AIG, 2, 0, 1, 'segment'),
        Member('AIL', _AIL, 3, 0, 1, 'segment'),
        Member('AIP', _AIP, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('AIS', _AIS, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('AIG', _AIG, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('AIL', _AIL, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 1, 1, member=Member('AIP', _AIP, 4, 1, 1, 'segment')),
        )),
    )

    AIS: Optional[_AIS] = Field(
        default=None,
        title="AIS",
        description="Appointment Information",
    )

    AIG: Optional[_AIG] = Field(
        default=None,
        title="AIG",
        description="Appointment Information - General Resource",
    )

    AIL: Optional[_AIL] = Field(
        default=None,
        title="AIL",
        description="Appointment Information - Location Resource",
    )

    AIP: Optional[_AIP] = Field(
        default=None,
        title="AIP",
        description="Appointment Information - Personnel Resource",
    )

    model_config = ConfigDict(populate_by_name=True)
