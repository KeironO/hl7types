"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: MFN_M07.MF_CLIN_STUDY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CM0 import CM0
from ..segments.MFE import MFE

from .MFN_M07_MF_PHASE_SCHED_DETAIL import MFN_M07_MF_PHASE_SCHED_DETAIL

_CM0 = CM0
_MFE = MFE
_MFN_M07_MF_PHASE_SCHED_DETAIL = MFN_M07_MF_PHASE_SCHED_DETAIL


class MFN_M07_MF_CLIN_STUDY(HL7Group):
    """HL7 v2 MFN_M07.MF_CLIN_STUDY group.

    Attributes:
        MFE (MFE): Master file entry segment, required
        CM0 (CM0): Clinical Study Master, required
        MF_PHASE_SCHED_DETAIL (Optional[List[MFN_M07_MF_PHASE_SCHED_DETAIL]]): optional
    """

    group_name = 'MFN_M07.MF_CLIN_STUDY'
    version = '2.3'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('CM0', _CM0, 2, 1, 1, 'segment'),
        Member('MF_PHASE_SCHED_DETAIL', _MFN_M07_MF_PHASE_SCHED_DETAIL, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('CM0', _CM0, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('MF_PHASE_SCHED_DETAIL', _MFN_M07_MF_PHASE_SCHED_DETAIL, 3, 0, None, 'group')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master file entry segment",
    )

    CM0: _CM0 = Field(
        title="CM0",
        description="Clinical Study Master",
    )

    MF_PHASE_SCHED_DETAIL: Optional[List[_MFN_M07_MF_PHASE_SCHED_DETAIL]] = Field(
        default=None,
        title="MF_PHASE_SCHED_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
