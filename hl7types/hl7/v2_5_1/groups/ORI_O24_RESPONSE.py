"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORI_O24.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORI_O24_ORDER import ORI_O24_ORDER
from .ORI_O24_PATIENT import ORI_O24_PATIENT

_ORI_O24_ORDER = ORI_O24_ORDER
_ORI_O24_PATIENT = ORI_O24_PATIENT


class ORI_O24_RESPONSE(HL7Group):
    """HL7 v2 ORI_O24.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORI_O24_PATIENT]): optional
        ORDER (List[ORI_O24_ORDER]): required
    """

    group_name = 'ORI_O24.RESPONSE'
    version = '2.5.1'
    declared_members = (
        Member('PATIENT', _ORI_O24_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _ORI_O24_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORI_O24_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _ORI_O24_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORI_O24_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_ORI_O24_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
