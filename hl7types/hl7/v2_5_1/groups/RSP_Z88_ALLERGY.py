"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RSP_Z88.ALLERGY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1

from .RSP_Z88_VISIT import RSP_Z88_VISIT

_AL1 = AL1
_RSP_Z88_VISIT = RSP_Z88_VISIT


class RSP_Z88_ALLERGY(HL7Group):
    """HL7 v2 RSP_Z88.ALLERGY group.

    Attributes:
        AL1 (List[AL1]): Patient Allergy Information, required
        VISIT (Optional[RSP_Z88_VISIT]): optional
    """

    group_name = 'RSP_Z88.ALLERGY'
    version = '2.5.1'
    declared_members = (
        Member('AL1', _AL1, 1, 1, None, 'segment'),
        Member('VISIT', _RSP_Z88_VISIT, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('AL1', _AL1, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('VISIT', _RSP_Z88_VISIT, 2, 0, 1, 'group')),
        )),
    )

    AL1: List[_AL1] = Field(
        min_length=1,
        title="AL1",
        description="Patient Allergy Information",
    )

    VISIT: Optional[_RSP_Z88_VISIT] = Field(
        default=None,
        title="VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
