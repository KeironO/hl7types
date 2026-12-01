"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ORL_O22.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.PID import PID

from .ORL_O22_GENERAL_ORDER import ORL_O22_GENERAL_ORDER

_ORL_O22_GENERAL_ORDER = ORL_O22_GENERAL_ORDER
_PID = PID


class ORL_O22_PATIENT(HL7Group):
    """HL7 v2 ORL_O22.PATIENT group.

    Attributes:
        PID (PID): Patient identification, required
        GENERAL_ORDER (List[ORL_O22_GENERAL_ORDER]): required
    """

    group_name = 'ORL_O22.PATIENT'
    version = '2.4'
    declared_members = (
        Member('PID', _PID, 1, 1, 1, 'segment'),
        Member('GENERAL_ORDER', _ORL_O22_GENERAL_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('PID', _PID, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('GENERAL_ORDER', _ORL_O22_GENERAL_ORDER, 2, 1, None, 'group')),
        )),
    )

    PID: _PID = Field(
        title="PID",
        description="Patient identification",
    )

    GENERAL_ORDER: List[_ORL_O22_GENERAL_ORDER] = Field(
        min_length=1,
        title="GENERAL_ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
