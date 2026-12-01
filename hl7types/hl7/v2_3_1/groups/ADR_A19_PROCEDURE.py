"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ADR_A19.PROCEDURE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PR1 import PR1
from ..segments.ROL import ROL

_PR1 = PR1
_ROL = ROL


class ADR_A19_PROCEDURE(HL7Group):
    """HL7 v2 ADR_A19.PROCEDURE group.

    Attributes:
        PR1 (PR1): PR1 - procedures segment, required
        ROL (Optional[List[ROL]]): Role, optional
    """

    group_name = 'ADR_A19.PROCEDURE'
    version = '2.3.1'
    declared_members = (
        Member('PR1', _PR1, 1, 1, 1, 'segment'),
        Member('ROL', _ROL, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PR1', _PR1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('ROL', _ROL, 2, 0, None, 'segment')),
        )),
    )

    PR1: _PR1 = Field(
        title="PR1",
        description="PR1 - procedures segment",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
