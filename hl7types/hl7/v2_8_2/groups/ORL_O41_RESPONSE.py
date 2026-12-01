"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: ORL_O41.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORL_O41_ORDER import ORL_O41_ORDER
from .ORL_O41_PATIENT import ORL_O41_PATIENT

_ORL_O41_ORDER = ORL_O41_ORDER
_ORL_O41_PATIENT = ORL_O41_PATIENT


class ORL_O41_RESPONSE(HL7Group):
    """HL7 v2 ORL_O41.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORL_O41_PATIENT]): optional
        ORDER (Optional[List[ORL_O41_ORDER]]): optional
    """

    group_name = 'ORL_O41.RESPONSE'
    version = '2.8.2'
    declared_members = (
        Member('PATIENT', _ORL_O41_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _ORL_O41_ORDER, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORL_O41_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 0, None, member=Member('ORDER', _ORL_O41_ORDER, 2, 0, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORL_O41_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: Optional[List[_ORL_O41_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
