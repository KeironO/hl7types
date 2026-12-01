"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.2
Class: ORR_O02.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.PID import PID

from .ORR_O02_ORDER import ORR_O02_ORDER

_NTE = NTE
_ORR_O02_ORDER = ORR_O02_ORDER
_PID = PID


class ORR_O02_PATIENT(HL7Group):
    """HL7 v2 ORR_O02.PATIENT group.

    Attributes:
        PID (Optional[PID]): PATIENT IDENTIFICATION, optional
        NTE (Optional[List[NTE]]): NOTES AND COMMENTS, optional
        ORDER (List[ORR_O02_ORDER]): required
    """

    group_name = 'ORR_O02.PATIENT'
    version = '2.2'
    declared_members = (
        Member('PID', _PID, 1, 0, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('ORDER', _ORR_O02_ORDER, 3, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PID', _PID, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, None, member=Member('ORDER', _ORR_O02_ORDER, 3, 1, None, 'group')),
        )),
    )

    PID: Optional[_PID] = Field(
        default=None,
        title="PID",
        description="PATIENT IDENTIFICATION",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NOTES AND COMMENTS",
    )

    ORDER: List[_ORR_O02_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
