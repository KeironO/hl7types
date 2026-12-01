"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CCM_I21.APPOINTMENT_HISTORY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SCH import SCH

from .CCM_I21_RESOURCES import CCM_I21_RESOURCES

_CCM_I21_RESOURCES = CCM_I21_RESOURCES
_SCH = SCH


class CCM_I21_APPOINTMENT_HISTORY(HL7Group):
    """HL7 v2 CCM_I21.APPOINTMENT_HISTORY group.

    Attributes:
        SCH (SCH): Scheduling Activity Information, required
        RESOURCES (Optional[List[CCM_I21_RESOURCES]]): optional
    """

    group_name = 'CCM_I21.APPOINTMENT_HISTORY'
    version = '2.8.2'
    declared_members = (
        Member('SCH', _SCH, 1, 1, 1, 'segment'),
        Member('RESOURCES', _CCM_I21_RESOURCES, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SCH', _SCH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('RESOURCES', _CCM_I21_RESOURCES, 2, 0, None, 'group')),
        )),
    )

    SCH: _SCH = Field(
        title="SCH",
        description="Scheduling Activity Information",
    )

    RESOURCES: Optional[List[_CCM_I21_RESOURCES]] = Field(
        default=None,
        title="RESOURCES",
    )

    model_config = ConfigDict(populate_by_name=True)
