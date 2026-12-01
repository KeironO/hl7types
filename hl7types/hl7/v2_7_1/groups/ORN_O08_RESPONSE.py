"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: ORN_O08.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORN_O08_ORDER import ORN_O08_ORDER
from .ORN_O08_PATIENT import ORN_O08_PATIENT

_ORN_O08_ORDER = ORN_O08_ORDER
_ORN_O08_PATIENT = ORN_O08_PATIENT


class ORN_O08_RESPONSE(HL7Group):
    """HL7 v2 ORN_O08.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORN_O08_PATIENT]): optional
        ORDER (List[ORN_O08_ORDER]): required
    """

    group_name = 'ORN_O08.RESPONSE'
    version = '2.7.1'
    declared_members = (
        Member('PATIENT', _ORN_O08_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _ORN_O08_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORN_O08_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _ORN_O08_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORN_O08_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_ORN_O08_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
