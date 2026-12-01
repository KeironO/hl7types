"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: RSP_Z82.VISIT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AL1 import AL1

from .RSP_Z82_PATIENT_VISIT import RSP_Z82_PATIENT_VISIT

_AL1 = AL1
_RSP_Z82_PATIENT_VISIT = RSP_Z82_PATIENT_VISIT


class RSP_Z82_VISIT(HL7Group):
    """HL7 v2 RSP_Z82.VISIT group.

    Attributes:
        AL1 (List[AL1]): Patient allergy information, required
        PATIENT_VISIT (Optional[RSP_Z82_PATIENT_VISIT]): optional
    """

    group_name = 'RSP_Z82.VISIT'
    version = '2.4'
    declared_members = (
        Member('AL1', _AL1, 1, 1, None, 'segment'),
        Member('PATIENT_VISIT', _RSP_Z82_PATIENT_VISIT, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('AL1', _AL1, 1, 1, None, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('PATIENT_VISIT', _RSP_Z82_PATIENT_VISIT, 2, 0, 1, 'group')),
        )),
    )

    AL1: List[_AL1] = Field(
        min_length=1,
        title="AL1",
        description="Patient allergy information",
    )

    PATIENT_VISIT: Optional[_RSP_Z82_PATIENT_VISIT] = Field(
        default=None,
        title="PATIENT_VISIT",
    )

    model_config = ConfigDict(populate_by_name=True)
