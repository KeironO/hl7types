"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: BAR_P02.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PID import PID
from ..segments.PV1 import PV1

_PID = PID
_PV1 = PV1


class BAR_P02_PATIENT(HL7Group):
    """HL7 v2 BAR_P02.PATIENT group.

    Attributes:
        PID (PID): PATIENT IDENTIFICATION, required
        PV1 (Optional[PV1]): PATIENT VISIT, optional
    """

    group_name = 'BAR_P02.PATIENT'
    version = '2.2'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PV1', _PV1, 2, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PV1', _PV1, 2, 0, 1, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PATIENT IDENTIFICATION",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="PATIENT VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
