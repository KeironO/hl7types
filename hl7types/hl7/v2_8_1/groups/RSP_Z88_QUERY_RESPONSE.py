"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_Z88.QUERY_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .RSP_Z88_COMMON_ORDER import RSP_Z88_COMMON_ORDER
from .RSP_Z88_PATIENT import RSP_Z88_PATIENT

_RSP_Z88_COMMON_ORDER = RSP_Z88_COMMON_ORDER
_RSP_Z88_PATIENT = RSP_Z88_PATIENT


class RSP_Z88_QUERY_RESPONSE(HL7Group):
    """HL7 v2 RSP_Z88.QUERY_RESPONSE group.

    Attributes:
        PATIENT (Optional[RSP_Z88_PATIENT]): optional
        COMMON_ORDER (List[RSP_Z88_COMMON_ORDER]): required
    """

    group_name = 'RSP_Z88.QUERY_RESPONSE'
    version = '2.8.1'
    declared_members = (
        Member('PATIENT', _RSP_Z88_PATIENT, 1, 0, 1, 'group'),
        Member('COMMON_ORDER', _RSP_Z88_COMMON_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _RSP_Z88_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('COMMON_ORDER', _RSP_Z88_COMMON_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_RSP_Z88_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    COMMON_ORDER: List[_RSP_Z88_COMMON_ORDER] = Field(
        min_length=1,
        title="COMMON_ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
