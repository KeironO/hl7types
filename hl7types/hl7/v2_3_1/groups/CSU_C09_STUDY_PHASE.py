"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: CSU_C09.STUDY_PHASE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CSP import CSP

from .CSU_C09_STUDY_SCHEDULE import CSU_C09_STUDY_SCHEDULE

_CSP = CSP
_CSU_C09_STUDY_SCHEDULE = CSU_C09_STUDY_SCHEDULE


class CSU_C09_STUDY_PHASE(HL7Group):
    """HL7 v2 CSU_C09.STUDY_PHASE group.

    Attributes:
        CSP (Optional[CSP]): CSP - clinical study phase segment, optional
        STUDY_SCHEDULE (List[CSU_C09_STUDY_SCHEDULE]): required
    """

    group_name = 'CSU_C09.STUDY_PHASE'
    version = '2.3.1'
    declared_members = (
        Member('CSP', _CSP, 1, 0, 1, 'segment'),
        Member('STUDY_SCHEDULE', _CSU_C09_STUDY_SCHEDULE, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('CSP', _CSP, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('STUDY_SCHEDULE', _CSU_C09_STUDY_SCHEDULE, 2, 1, None, 'group')),
        )),
    )

    CSP: Optional[_CSP] = Field(
        default=None,
        title="CSP",
        description="CSP - clinical study phase segment",
    )

    STUDY_SCHEDULE: List[_CSU_C09_STUDY_SCHEDULE] = Field(
        min_length=1,
        title="STUDY_SCHEDULE",
    )

    model_config = ConfigDict(populate_by_name=True)
