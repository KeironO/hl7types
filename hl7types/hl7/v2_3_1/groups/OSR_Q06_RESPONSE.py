"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: OSR_Q06.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .OSR_Q06_OBSERVATION import OSR_Q06_OBSERVATION
from .OSR_Q06_PATIENT import OSR_Q06_PATIENT

_OSR_Q06_OBSERVATION = OSR_Q06_OBSERVATION
_OSR_Q06_PATIENT = OSR_Q06_PATIENT


class OSR_Q06_RESPONSE(HL7Group):
    """HL7 v2 OSR_Q06.RESPONSE group.

    Attributes:
        PATIENT (Optional[OSR_Q06_PATIENT]): optional
        OBSERVATION (List[OSR_Q06_OBSERVATION]): required
    """

    group_name = 'OSR_Q06.RESPONSE'
    version = '2.3.1'
    declared_members = (
        Member('PATIENT', _OSR_Q06_PATIENT, 1, 0, 1, 'group'),
        Member('OBSERVATION', _OSR_Q06_OBSERVATION, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _OSR_Q06_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('OBSERVATION', _OSR_Q06_OBSERVATION, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_OSR_Q06_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    OBSERVATION: List[_OSR_Q06_OBSERVATION] = Field(
        min_length=1,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
