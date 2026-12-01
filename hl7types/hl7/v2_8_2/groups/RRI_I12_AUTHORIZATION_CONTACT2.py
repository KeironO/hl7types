"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RRI_I12.AUTHORIZATION_CONTACT2
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AUT import AUT
from ..segments.CTD import CTD

_AUT = AUT
_CTD = CTD


class RRI_I12_AUTHORIZATION_CONTACT2(HL7Group):
    """HL7 v2 RRI_I12.AUTHORIZATION_CONTACT2 group.

    Attributes:
        AUT (AUT): Authorization Information, required
        CTD (Optional[CTD]): Contact Data, optional
    """

    group_name = 'RRI_I12.AUTHORIZATION_CONTACT2'
    version = '2.8.2'
    declared_members = (
        Member('AUT', _AUT, 1, 1, 1, 'segment'),
        Member('CTD', _CTD, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('AUT', _AUT, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('CTD', _CTD, 2, 0, 1, 'segment')),
        )),
    )

    AUT: _AUT = Field(
        title="AUT",
        description="Authorization Information",
    )

    CTD: Optional[_CTD] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    model_config = ConfigDict(populate_by_name=True)
