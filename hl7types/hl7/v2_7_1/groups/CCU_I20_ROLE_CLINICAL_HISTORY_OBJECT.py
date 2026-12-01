"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCU_I20.ROLE_CLINICAL_HISTORY_OBJECT
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PRD import PRD
from ..segments.ROL import ROL

_PRD = PRD
_ROL = ROL


class CCU_I20_ROLE_CLINICAL_HISTORY_OBJECT(HL7Group):
    """HL7 v2 CCU_I20.ROLE_CLINICAL_HISTORY_OBJECT group.

    Attributes:
        ROL (Optional[ROL]): Role, optional
        PRD (Optional[PRD]): Provider Data, optional
    """

    group_name = 'CCU_I20.ROLE_CLINICAL_HISTORY_OBJECT'
    version = '2.7.1'
    declared_members = (
        Member('ROL', _ROL, 1, 0, 1, 'segment'),
        Member('PRD', _PRD, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('choice', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ROL', _ROL, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('PRD', _PRD, 2, 1, 1, 'segment')),
        )),
    )

    ROL: Optional[_ROL] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    PRD: Optional[_PRD] = Field(
        default=None,
        title="PRD",
        description="Provider Data",
    )

    model_config = ConfigDict(populate_by_name=True)
