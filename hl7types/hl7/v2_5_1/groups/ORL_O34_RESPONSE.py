"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORL_O34.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORL_O34_PATIENT import ORL_O34_PATIENT

_ORL_O34_PATIENT = ORL_O34_PATIENT


class ORL_O34_RESPONSE(HL7Group):
    """HL7 v2 ORL_O34.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORL_O34_PATIENT]): optional
    """

    group_name = 'ORL_O34.RESPONSE'
    version = '2.5.1'
    declared_members = (
        Member('PATIENT', _ORL_O34_PATIENT, 1, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORL_O34_PATIENT, 1, 0, 1, 'group')),
        )),
    )

    PATIENT: Optional[_ORL_O34_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
