"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: SRM_S01.LOCATION_RESOURCE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AIL import AIL
from ..segments.APR import APR
from ..segments.NTE import NTE

_AIL = AIL
_APR = APR
_NTE = NTE


class SRM_S01_LOCATION_RESOURCE(HL7Group):
    """HL7 v2 SRM_S01.LOCATION_RESOURCE group.

    Attributes:
        AIL (AIL): Appointment Information - Location Resource, required
        APR (Optional[APR]): Appointment Preferences, optional
        NTE (Optional[List[NTE]]): Notes and comments segment, optional
    """

    group_name = 'SRM_S01.LOCATION_RESOURCE'
    version = '2.3'
    declared_members = (
        Member('AIL', _AIL, 1, 1, 1, 'segment'),
        Member('APR', _APR, 2, 0, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('AIL', _AIL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('APR', _APR, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
        )),
    )

    AIL: _AIL = Field(
        title="AIL",
        description="Appointment Information - Location Resource",
    )

    APR: Optional[_APR] = Field(
        default=None,
        title="APR",
        description="Appointment Preferences",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
