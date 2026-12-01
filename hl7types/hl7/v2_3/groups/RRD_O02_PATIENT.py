"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3
Class: RRD_O02.PATIENT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .RRD_O02_ORDER import RRD_O02_ORDER
from .RRD_O02_RESPONSE import RRD_O02_RESPONSE

_RRD_O02_ORDER = RRD_O02_ORDER
_RRD_O02_RESPONSE = RRD_O02_RESPONSE


class RRD_O02_PATIENT(HL7Group):
    """HL7 v2 RRD_O02.PATIENT group.

    Attributes:
        RESPONSE (Optional[RRD_O02_RESPONSE]): optional
        ORDER (List[RRD_O02_ORDER]): required
    """

    group_name = 'RRD_O02.PATIENT'
    version = '2.3'
    declared_members = (
        Member('RESPONSE', _RRD_O02_RESPONSE, 1, 0, 1, 'group'),
        Member('ORDER', _RRD_O02_ORDER, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('RESPONSE', _RRD_O02_RESPONSE, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORDER', _RRD_O02_ORDER, 2, 1, None, 'group')),
        )),
    )

    RESPONSE: Optional[_RRD_O02_RESPONSE] = Field(
        default=None,
        title="RESPONSE",
    )

    ORDER: List[_RRD_O02_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
