"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: ORM_O01.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PID import PID
from ..segments.PV1 import PV1

_NTE = NTE
_PID = PID
_PV1 = PV1


class ORM_O01_PATIENT(HL7Group):
    """HL7 v2 ORM_O01.PATIENT group.

    Attributes:
        PID (PID): PATIENT IDENTIFICATION, required
        NTE (Optional[List[NTE]]): NOTES AND COMMENTS, optional
        PV1 (Optional[PV1]): PATIENT VISIT, optional
    """

    group_name = 'ORM_O01.PATIENT'
    version = '2.1'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('PV1', _PV1, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PV1', _PV1, 3, 0, 1, 'segment')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="PATIENT IDENTIFICATION",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NOTES AND COMMENTS",
    )

    PV1: Optional[_PV1] = Field(
        default=None,
        title="PV1",
        description="PATIENT VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
