"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: BAR_P10.PROCEDURE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.GP2 import GP2
from ..segments.PR1 import PR1

_GP2 = GP2
_PR1 = PR1


class BAR_P10_PROCEDURE(HL7Group):
    """HL7 v2 BAR_P10.PROCEDURE group.

    Attributes:
        PR1 (PR1): Procedures, required
        GP2 (Optional[GP2]): Grouping/Reimbursement - Procedure Line Item, optional
    """

    group_name = 'BAR_P10.PROCEDURE'
    version = '2.7.1'
    declared_members = (
        Member('PR1', _PR1, 1, 1, 1, 'segment'),
        Member('GP2', _GP2, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PR1', _PR1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('GP2', _GP2, 2, 0, 1, 'segment')),
        )),
    )

    PR1: _PR1 = Field(
        title="PR1",
        description="Procedures",
    )

    GP2: Optional[_GP2] = Field(
        default=None,
        title="GP2",
        description="Grouping/Reimbursement - Procedure Line Item",
    )

    model_config = ConfigDict(populate_by_name=True)
