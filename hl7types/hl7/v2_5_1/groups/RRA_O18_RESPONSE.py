"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RRA_O18.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .RRA_O18_ORDER import RRA_O18_ORDER
from .RRA_O18_PATIENT import RRA_O18_PATIENT

_RRA_O18_ORDER = RRA_O18_ORDER
_RRA_O18_PATIENT = RRA_O18_PATIENT


class RRA_O18_RESPONSE(HL7Group):
    """HL7 v2 RRA_O18.RESPONSE group.

    Attributes:
        PATIENT (Optional[RRA_O18_PATIENT]): optional
        ORDER (List[RRA_O18_ORDER]): required
    """

    group_name = 'RRA_O18.RESPONSE'
    version = '2.5.1'
    declared_members = (
        Member('PATIENT', _RRA_O18_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _RRA_O18_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _RRA_O18_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _RRA_O18_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_RRA_O18_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_RRA_O18_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
