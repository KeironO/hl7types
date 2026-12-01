"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORB_O28.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORB_O28_PATIENT import ORB_O28_PATIENT

_ORB_O28_PATIENT = ORB_O28_PATIENT


class ORB_O28_RESPONSE(HL7Group):
    """HL7 v2 ORB_O28.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORB_O28_PATIENT]): optional
    """

    group_name = 'ORB_O28.RESPONSE'
    version = '2.8.2'
    declared_members = (
        Member('PATIENT', _ORB_O28_PATIENT, 1, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORB_O28_PATIENT, 1, 0, 1, 'group')),
        )),
    )

    PATIENT: Optional[_ORB_O28_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    model_config = ConfigDict(populate_by_name=True)
