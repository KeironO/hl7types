"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: ORP_O10.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORP_O10_ORDER import ORP_O10_ORDER
from .ORP_O10_PATIENT import ORP_O10_PATIENT

_ORP_O10_ORDER = ORP_O10_ORDER
_ORP_O10_PATIENT = ORP_O10_PATIENT


class ORP_O10_RESPONSE(HL7Group):
    """HL7 v2 ORP_O10.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORP_O10_PATIENT]): optional
        ORDER (List[ORP_O10_ORDER]): required
    """

    group_name = 'ORP_O10.RESPONSE'
    version = '2.7.1'
    declared_members = (
        Member('PATIENT', _ORP_O10_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _ORP_O10_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORP_O10_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _ORP_O10_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORP_O10_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_ORP_O10_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
