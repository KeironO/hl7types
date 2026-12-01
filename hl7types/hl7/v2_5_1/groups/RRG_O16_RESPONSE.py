"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RRG_O16.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .RRG_O16_ORDER import RRG_O16_ORDER
from .RRG_O16_PATIENT import RRG_O16_PATIENT

_RRG_O16_ORDER = RRG_O16_ORDER
_RRG_O16_PATIENT = RRG_O16_PATIENT


class RRG_O16_RESPONSE(HL7Group):
    """HL7 v2 RRG_O16.RESPONSE group.

    Attributes:
        PATIENT (Optional[RRG_O16_PATIENT]): optional
        ORDER (List[RRG_O16_ORDER]): required
    """

    group_name = 'RRG_O16.RESPONSE'
    version = '2.5.1'
    declared_members = (
        Member('PATIENT', _RRG_O16_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _RRG_O16_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _RRG_O16_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _RRG_O16_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_RRG_O16_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_RRG_O16_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
