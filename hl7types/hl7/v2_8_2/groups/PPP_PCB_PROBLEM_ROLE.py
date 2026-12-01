"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: PPP_PCB.PROBLEM_ROLE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ROL import ROL
from ..segments.VAR import VAR

_ROL = ROL
_VAR = VAR


class PPP_PCB_PROBLEM_ROLE(HL7Group):
    """HL7 v2 PPP_PCB.PROBLEM_ROLE group.

    Attributes:
        ROL (ROL): Role, required
        VAR (Optional[List[VAR]]): Variance, optional
    """

    group_name = 'PPP_PCB.PROBLEM_ROLE'
    version = '2.8.2'
    declared_members = (
        Member('ROL', _ROL, 1, 1, 1, 'segment'),
        Member('VAR', _VAR, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ROL', _ROL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('VAR', _VAR, 2, 0, None, 'segment')),
        )),
    )

    ROL: _ROL = Field(
        title="ROL",
        description="Role",
    )

    VAR: Optional[List[_VAR]] = Field(
        default=None,
        title="VAR",
        description="Variance",
    )

    model_config = ConfigDict(populate_by_name=True)
