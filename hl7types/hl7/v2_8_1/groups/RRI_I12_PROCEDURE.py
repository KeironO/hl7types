"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RRI_I12.PROCEDURE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PR1 import PR1

from .RRI_I12_AUTHORIZATION_CONTACT2 import RRI_I12_AUTHORIZATION_CONTACT2

_PR1 = PR1
_RRI_I12_AUTHORIZATION_CONTACT2 = RRI_I12_AUTHORIZATION_CONTACT2


class RRI_I12_PROCEDURE(HL7Group):
    """HL7 v2 RRI_I12.PROCEDURE group.

    Attributes:
        PR1 (PR1): Procedures, required
        AUTHORIZATION_CONTACT2 (Optional[RRI_I12_AUTHORIZATION_CONTACT2]): optional
    """

    group_name = 'RRI_I12.PROCEDURE'
    version = '2.8.1'
    declared_members = (
        Member('PR1', _PR1, 1, 1, 1, 'segment'),
        Member('AUTHORIZATION_CONTACT2', _RRI_I12_AUTHORIZATION_CONTACT2, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PR1', _PR1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('AUTHORIZATION_CONTACT2', _RRI_I12_AUTHORIZATION_CONTACT2, 2, 0, 1, 'group')),
        )),
    )

    PR1: _PR1 = Field(
        title="PR1",
        description="Procedures",
    )

    AUTHORIZATION_CONTACT2: Optional[_RRI_I12_AUTHORIZATION_CONTACT2] = Field(
        default=None,
        title="AUTHORIZATION_CONTACT2",
    )

    model_config = ConfigDict(populate_by_name=True)
