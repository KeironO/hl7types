"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OSR_Q06.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .OSR_Q06_ORDER import OSR_Q06_ORDER
from .OSR_Q06_PATIENT import OSR_Q06_PATIENT

_OSR_Q06_ORDER = OSR_Q06_ORDER
_OSR_Q06_PATIENT = OSR_Q06_PATIENT


class OSR_Q06_RESPONSE(HL7Group):
    """HL7 v2 OSR_Q06.RESPONSE group.

    Attributes:
        PATIENT (Optional[OSR_Q06_PATIENT]): optional
        ORDER (List[OSR_Q06_ORDER]): required
    """

    group_name = 'OSR_Q06.RESPONSE'
    version = '2.5.1'
    declared_members = (
        Member('PATIENT', _OSR_Q06_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _OSR_Q06_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _OSR_Q06_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _OSR_Q06_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_OSR_Q06_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_OSR_Q06_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
