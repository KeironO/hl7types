"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORL_O42.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORL_O42_PATIENT import ORL_O42_PATIENT
from .ORL_O42_SPECIMEN import ORL_O42_SPECIMEN

_ORL_O42_PATIENT = ORL_O42_PATIENT
_ORL_O42_SPECIMEN = ORL_O42_SPECIMEN


class ORL_O42_RESPONSE(HL7Group):
    """HL7 v2 ORL_O42.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORL_O42_PATIENT]): optional
        SPECIMEN (List[ORL_O42_SPECIMEN]): required
    """

    group_name = 'ORL_O42.RESPONSE'
    version = '2.8.2'
    declared_members = (
        Member('PATIENT', _ORL_O42_PATIENT, 1, 0, 1, 'group'),
        Member('SPECIMEN', _ORL_O42_SPECIMEN, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORL_O42_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('SPECIMEN', _ORL_O42_SPECIMEN, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORL_O42_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    SPECIMEN: List[_ORL_O42_SPECIMEN] = Field(
        min_length=1,
        title="SPECIMEN",
    )

    model_config = ConfigDict(populate_by_name=True)
