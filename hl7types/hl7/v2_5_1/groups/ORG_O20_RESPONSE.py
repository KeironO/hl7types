"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORG_O20.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORG_O20_ORDER import ORG_O20_ORDER
from .ORG_O20_PATIENT import ORG_O20_PATIENT

_ORG_O20_ORDER = ORG_O20_ORDER
_ORG_O20_PATIENT = ORG_O20_PATIENT


class ORG_O20_RESPONSE(HL7Group):
    """HL7 v2 ORG_O20.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORG_O20_PATIENT]): optional
        ORDER (List[ORG_O20_ORDER]): required
    """

    group_name = 'ORG_O20.RESPONSE'
    version = '2.5.1'
    declared_members = (
        Member('PATIENT', _ORG_O20_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _ORG_O20_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORG_O20_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _ORG_O20_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORG_O20_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_ORG_O20_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
