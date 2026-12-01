"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: RSP_K31.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .RSP_K31_ORDER import RSP_K31_ORDER
from .RSP_K31_PATIENT import RSP_K31_PATIENT

_RSP_K31_ORDER = RSP_K31_ORDER
_RSP_K31_PATIENT = RSP_K31_PATIENT


class RSP_K31_RESPONSE(HL7Group):
    """HL7 v2 RSP_K31.RESPONSE group.

    Attributes:
        PATIENT (Optional[RSP_K31_PATIENT]): optional
        ORDER (List[RSP_K31_ORDER]): required
    """

    group_name = 'RSP_K31.RESPONSE'
    version = '2.7.1'
    declared_members = (
        Member('PATIENT', _RSP_K31_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _RSP_K31_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _RSP_K31_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _RSP_K31_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_RSP_K31_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_RSP_K31_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
