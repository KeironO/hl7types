"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.6
Class: ORL_O22.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PID import PID

from .ORL_O22_ORDER import ORL_O22_ORDER

_ORL_O22_ORDER = ORL_O22_ORDER
_PID = PID


class ORL_O22_RESPONSE(HL7Group):
    """HL7 v2 ORL_O22.RESPONSE group.

    Attributes:
        PID (PID): Patient Identification, required
        ORDER (Optional[List[ORL_O22_ORDER]]): optional
    """

    group_name = 'ORL_O22.RESPONSE'
    version = '2.6'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('ORDER', _ORL_O22_ORDER, 2, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('ORDER', _ORL_O22_ORDER, 2, 0, None, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient Identification",
    )

    ORDER: Optional[List[_ORL_O22_ORDER]] = Field(
        default=None,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
