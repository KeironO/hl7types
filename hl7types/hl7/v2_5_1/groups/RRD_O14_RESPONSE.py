"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: RRD_O14.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .RRD_O14_ORDER import RRD_O14_ORDER
from .RRD_O14_PATIENT import RRD_O14_PATIENT

_RRD_O14_ORDER = RRD_O14_ORDER
_RRD_O14_PATIENT = RRD_O14_PATIENT


class RRD_O14_RESPONSE(HL7Group):
    """HL7 v2 RRD_O14.RESPONSE group.

    Attributes:
        PATIENT (Optional[RRD_O14_PATIENT]): optional
        ORDER (List[RRD_O14_ORDER]): required
    """

    group_name = 'RRD_O14.RESPONSE'
    version = '2.5.1'
    declared_members = (
        Member('PATIENT', _RRD_O14_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _RRD_O14_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _RRD_O14_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _RRD_O14_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_RRD_O14_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_RRD_O14_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
