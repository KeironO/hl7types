"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: BRP_O30.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .BRP_O30_PATIENT import BRP_O30_PATIENT

_BRP_O30_PATIENT = BRP_O30_PATIENT


class BRP_O30_RESPONSE(HL7Group):
    """HL7 v2 BRP_O30.RESPONSE group.

    Attributes:
        PATIENT (Optional[BRP_O30_PATIENT]): optional
    """

    group_name = 'BRP_O30.RESPONSE'
    version = '2.7.1'
    declared_members = (
        Member('PATIENT', _BRP_O30_PATIENT, 1, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _BRP_O30_PATIENT, 1, 0, 1, 'group')),
        )),
    )

    PATIENT: Optional[_BRP_O30_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
