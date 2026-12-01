"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MFN_M06.MF_PHASE_SCHED_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CM1 import CM1
from ..segments.CM2 import CM2

_CM1 = CM1
_CM2 = CM2


class MFN_M06_MF_PHASE_SCHED_DETAIL(HL7Group):
    """HL7 v2 MFN_M06.MF_PHASE_SCHED_DETAIL group.

    Attributes:
        CM1 (CM1): Clinical Study Phase Master, required
        CM2 (Optional[List[CM2]]): Clinical Study Schedule Master, optional
    """

    group_name = 'MFN_M06.MF_PHASE_SCHED_DETAIL'
    version = '2.5.1'
    declared_members = (
        Member('CM1', _CM1, 1, 1, 1, 'segment'),
        Member('CM2', _CM2, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('CM1', _CM1, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('CM2', _CM2, 2, 0, None, 'segment')),
        )),
    )

    CM1: _CM1 = Field(
        title="CM1",
        description="Clinical Study Phase Master",
    )

    CM2: Optional[List[_CM2]] = Field(
        default=None,
        title="CM2",
        description="Clinical Study Schedule Master",
    )

    model_config = ConfigDict(populate_by_name=True)
