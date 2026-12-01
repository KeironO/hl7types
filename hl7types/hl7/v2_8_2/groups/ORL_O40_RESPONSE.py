"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORL_O40.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORL_O40_PATIENT import ORL_O40_PATIENT

_ORL_O40_PATIENT = ORL_O40_PATIENT


class ORL_O40_RESPONSE(HL7Group):
    """HL7 v2 ORL_O40.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORL_O40_PATIENT]): optional
    """

    group_name = 'ORL_O40.RESPONSE'
    version = '2.8.2'
    declared_members = (
        Member('PATIENT', _ORL_O40_PATIENT, 1, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORL_O40_PATIENT, 1, 0, 1, 'group')),
        )),
    )

    PATIENT: Optional[_ORL_O40_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
