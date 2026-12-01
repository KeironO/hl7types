"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: CCU_I20.APPOINTMENT_HISTORY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.SCH import SCH

from .CCU_I20_RESOURCES import CCU_I20_RESOURCES

_CCU_I20_RESOURCES = CCU_I20_RESOURCES
_SCH = SCH


class CCU_I20_APPOINTMENT_HISTORY(HL7Group):
    """HL7 v2 CCU_I20.APPOINTMENT_HISTORY group.

    Attributes:
        SCH (SCH): Scheduling Activity Information, required
        RESOURCES (Optional[List[CCU_I20_RESOURCES]]): optional
    """

    group_name = 'CCU_I20.APPOINTMENT_HISTORY'
    version = '2.7.1'
    declared_members = (
        Member('SCH', _SCH, 1, 1, 1, 'segment'),
        Member('RESOURCES', _CCU_I20_RESOURCES, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SCH', _SCH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('RESOURCES', _CCU_I20_RESOURCES, 2, 0, None, 'group')),
        )),
    )

    SCH: _SCH = Field(
        title="SCH",
        description="Scheduling Activity Information",
    )

    RESOURCES: Optional[List[_CCU_I20_RESOURCES]] = Field(
        default=None,
        title="RESOURCES",
    )

    model_config = ConfigDict(populate_by_name=True)
