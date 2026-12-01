"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ADT_A39.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MRG import MRG
from ..segments.PD1 import PD1
from ..segments.PID import PID
from ..segments.PV1 import PV1

_MRG = MRG
_PD1 = PD1
_PID = PID
_PV1 = PV1


class ADT_A39_PATIENT(HL7Group):
    """HL7 v2 ADT_A39.PATIENT group.

    Attributes:
        PID (PID): PID - patient identification segment, required
        PD1 (Optional[PD1]): PD1 - patient additional demographic segment, optional
        MRG (MRG): MRG - merge patient information segment-, required
        PV1 (Optional[PV1]): PV1 - patient visit segment-, optional
    """

    group_name = 'ADT_A39.PATIENT'
    version = '2.3.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('PD1', _PD1, 2, 0, 1, 'segment'),
        Member('MRG', _MRG, 3, 1, 1, 'segment'),
        Member('PV1', _PV1, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PD1', _PD1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('MRG', _MRG, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PV1', _PV1, 4, 0, 1, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PID - patient identification segment",
    )

    PD1: Optional[_PD1] = Field(
        default=None,
        title="PD1",
        description="PD1 - patient additional demographic segment",
    )

    MRG: _MRG = Field(
        title="MRG",
        description="MRG - merge patient information segment-",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="PV1 - patient visit segment-",
    )

    model_config = ConfigDict(populate_by_name=True)
