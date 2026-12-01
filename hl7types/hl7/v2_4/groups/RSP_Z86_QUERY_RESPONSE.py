"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: RSP_Z86.QUERY_RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .RSP_Z86_PATIENT import RSP_Z86_PATIENT

_RSP_Z86_PATIENT = RSP_Z86_PATIENT


class RSP_Z86_QUERY_RESPONSE(HL7Group):
    """HL7 v2 RSP_Z86.QUERY_RESPONSE group.

    Attributes:
        PATIENT (Optional[RSP_Z86_PATIENT]): optional
    """

    group_name = 'RSP_Z86.QUERY_RESPONSE'
    version = '2.4'
    declared_members = (
        Member('PATIENT', _RSP_Z86_PATIENT, 1, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _RSP_Z86_PATIENT, 1, 0, 1, 'group')),
        )),
    )

    PATIENT: Optional[_RSP_Z86_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
