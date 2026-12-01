"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RRE_O12.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .RRE_O12_ORDER import RRE_O12_ORDER
from .RRE_O12_PATIENT import RRE_O12_PATIENT

_RRE_O12_ORDER = RRE_O12_ORDER
_RRE_O12_PATIENT = RRE_O12_PATIENT


class RRE_O12_RESPONSE(HL7Group):
    """HL7 v2 RRE_O12.RESPONSE group.

    Attributes:
        PATIENT (Optional[RRE_O12_PATIENT]): optional
        ORDER (List[RRE_O12_ORDER]): required
    """

    group_name = 'RRE_O12.RESPONSE'
    version = '2.5.1'
    declared_members = (
        Member('PATIENT', _RRE_O12_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _RRE_O12_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _RRE_O12_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _RRE_O12_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_RRE_O12_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_RRE_O12_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
