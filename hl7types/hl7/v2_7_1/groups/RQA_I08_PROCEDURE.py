"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RQA_I08.PROCEDURE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PR1 import PR1

from .RQA_I08_AUTHORIZATION import RQA_I08_AUTHORIZATION

_PR1 = PR1
_RQA_I08_AUTHORIZATION = RQA_I08_AUTHORIZATION


class RQA_I08_PROCEDURE(HL7Group):
    """HL7 v2 RQA_I08.PROCEDURE group.

    Attributes:
        PR1 (PR1): Procedures, required
        AUTHORIZATION (Optional[RQA_I08_AUTHORIZATION]): optional
    """

    group_name = 'RQA_I08.PROCEDURE'
    version = '2.7.1'
    declared_members = (
        Member('PR1', _PR1, 1, 1, 1, 'segment'),
        Member('AUTHORIZATION', _RQA_I08_AUTHORIZATION, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PR1', _PR1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('AUTHORIZATION', _RQA_I08_AUTHORIZATION, 2, 0, 1, 'group')),
        )),
    )

    PR1: _PR1 = Field(
        title="PR1",
        description="Procedures",
    )

    AUTHORIZATION: Optional[_RQA_I08_AUTHORIZATION] = Field(
        default=None,
        title="AUTHORIZATION",
    )

    model_config = ConfigDict(populate_by_name=True)
