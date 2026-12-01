"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: CCR_I16.APPOINTMENT_HISTORY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SCH import SCH

from .CCR_I16_RESOURCES import CCR_I16_RESOURCES

_CCR_I16_RESOURCES = CCR_I16_RESOURCES
_SCH = SCH


class CCR_I16_APPOINTMENT_HISTORY(HL7Group):
    """HL7 v2 CCR_I16.APPOINTMENT_HISTORY group.

    Attributes:
        SCH (SCH): Scheduling Activity Information, required
        RESOURCES (Optional[List[CCR_I16_RESOURCES]]): optional
    """

    group_name = 'CCR_I16.APPOINTMENT_HISTORY'
    version = '2.8.1'
    declared_members = (
        Member('SCH', _SCH, 1, 1, 1, 'segment'),
        Member('RESOURCES', _CCR_I16_RESOURCES, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SCH', _SCH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('RESOURCES', _CCR_I16_RESOURCES, 2, 0, None, 'group')),
        )),
    )

    SCH: _SCH = Field(
        title="SCH",
        description="Scheduling Activity Information",
    )

    RESOURCES: Optional[List[_CCR_I16_RESOURCES]] = Field(
        default=None,
        title="RESOURCES",
    )

    model_config = ConfigDict(populate_by_name=True)
