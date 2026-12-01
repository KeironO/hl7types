"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: VXX_V02.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NK1 import NK1
from ..segments.PID import PID

_NK1 = NK1
_PID = PID


class VXX_V02_PATIENT(HL7Group):
    """HL7 v2 VXX_V02.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        NK1 (Optional[List[NK1]]): NK1 - next of kin / associated parties segment-, optional
    """

    group_name = 'VXX_V02.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('NK1', _NK1, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NK1', _NK1, 2, 0, None, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="NK1 - next of kin / associated parties segment-",
    )

    model_config = ConfigDict(populate_by_name=True)
