"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SRR_S01.SCHEDULE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.SCH import SCH

from .SRR_S01_PATIENT import SRR_S01_PATIENT
from .SRR_S01_RESOURCES import SRR_S01_RESOURCES

_NTE = NTE
_SCH = SCH
_SRR_S01_PATIENT = SRR_S01_PATIENT
_SRR_S01_RESOURCES = SRR_S01_RESOURCES


class SRR_S01_SCHEDULE(HL7Group):
    """HL7 v2 SRR_S01.SCHEDULE group.

    Attributes:
        SCH (SCH): SCH - schedule activity information segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        PATIENT (Optional[List[SRR_S01_PATIENT]]): optional
        RESOURCES (List[SRR_S01_RESOURCES]): required
    """

    group_name = 'SRR_S01.SCHEDULE'
    version = '2.3.1'
    declared_members = (
        Member('SCH', _SCH, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('PATIENT', _SRR_S01_PATIENT, 3, 0, None, 'group'),
        Member('RESOURCES', _SRR_S01_RESOURCES, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('SCH', _SCH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PATIENT', _SRR_S01_PATIENT, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('RESOURCES', _SRR_S01_RESOURCES, 4, 1, None, 'group')),
        )),
    )

    SCH: _SCH = Field(
        title="SCH",
        description="SCH - schedule activity information segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    PATIENT: Optional[List[_SRR_S01_PATIENT]] = Field(
        default=None,
        title="PATIENT",
    )

    RESOURCES: List[_SRR_S01_RESOURCES] = Field(
        min_length=1,
        title="RESOURCES",
    )

    model_config = ConfigDict(populate_by_name=True)
