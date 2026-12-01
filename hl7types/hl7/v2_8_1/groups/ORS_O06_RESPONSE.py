"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: ORS_O06.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORS_O06_ORDER import ORS_O06_ORDER
from .ORS_O06_PATIENT import ORS_O06_PATIENT

_ORS_O06_ORDER = ORS_O06_ORDER
_ORS_O06_PATIENT = ORS_O06_PATIENT


class ORS_O06_RESPONSE(HL7Group):
    """HL7 v2 ORS_O06.RESPONSE group.

    Attributes:
        PATIENT (Optional[ORS_O06_PATIENT]): optional
        ORDER (List[ORS_O06_ORDER]): required
    """

    group_name = 'ORS_O06.RESPONSE'
    version = '2.8.1'
    declared_members = (
        Member('PATIENT', _ORS_O06_PATIENT, 1, 0, 1, 'group'),
        Member('ORDER', _ORS_O06_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PATIENT', _ORS_O06_PATIENT, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _ORS_O06_ORDER, 2, 1, None, 'group')),
        )),
    )

    PATIENT: Optional[_ORS_O06_PATIENT] = Field(
        default=None,
        title="PATIENT",
    )

    ORDER: List[_ORS_O06_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
