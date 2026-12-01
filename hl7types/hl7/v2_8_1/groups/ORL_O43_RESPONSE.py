"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ORL_O43.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORL_O43_PATIENT import ORL_O43_PATIENT
from .ORL_O43_SPECIMEN import ORL_O43_SPECIMEN

_ORL_O43_PATIENT = ORL_O43_PATIENT
_ORL_O43_SPECIMEN = ORL_O43_SPECIMEN


class ORL_O43_RESPONSE(HL7Group):
    """HL7 v2 ORL_O43.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORL_O43_PATIENT]): optional
        SPECIMEN (List[ORL_O43_SPECIMEN]): required
    """

    group_name = 'ORL_O43.RESPONSE'
    version = '2.8.1'
    declared_members = (
        Member('PATIENT', _ORL_O43_PATIENT, 1, 0, 1, 'group'),
        Member('SPECIMEN', _ORL_O43_SPECIMEN, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORL_O43_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('SPECIMEN', _ORL_O43_SPECIMEN, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORL_O43_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    SPECIMEN: List[_ORL_O43_SPECIMEN] = Field(
        min_length=1,
        title="SPECIMEN",
    )

    model_config = ConfigDict(populate_by_name=True)
