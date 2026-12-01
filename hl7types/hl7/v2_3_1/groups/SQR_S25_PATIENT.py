"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: SQR_S25.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.DG1 import DG1
from ..segments.PID import PID
from ..segments.PV1 import PV1
from ..segments.PV2 import PV2

_DG1 = DG1
_PID = PID
_PV1 = PV1
_PV2 = PV2


class SQR_S25_PATIENT(HL7Group):
    """HL7 v2 SQR_S25.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        PV1 (Optional[PV1]): PV1 - patient visit segment-, optional
        PV2 (Optional[PV2]): PV2 - patient visit - additional information segment, optional
        DG1 (Optional[DG1]): DG1 - diagnosis segment, optional
    """

    group_name = 'SQR_S25.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PV1', _PV1, 2, 0, 1, 'segment'),
        Member('PV2', _PV2, 3, 0, 1, 'segment'),
        Member('DG1', _DG1, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PV1', _PV1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PV2', _PV2, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('DG1', _DG1, 4, 0, 1, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="PV1 - patient visit segment-",
    )

    PV2: Optional[_PV2] = Field(
        default=None,
        title="PV2",
        description="PV2 - patient visit - additional information segment",
    )

    DG1: Optional[_DG1] = Field(
        default=None,
        title="DG1",
        description="DG1 - diagnosis segment",
    )

    model_config = ConfigDict(populate_by_name=True)
