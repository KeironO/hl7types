"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OPR_O38.RESPONSE
Type: Group
"""
from __future__ import annotations

from typing import List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .OPR_O38_ORDER import OPR_O38_ORDER

_OPR_O38_ORDER = OPR_O38_ORDER


class OPR_O38_RESPONSE(HL7Group):
    """HL7 v2 OPR_O38.RESPONSE group.

    Attributes:
        ORDER (List[OPR_O38_ORDER]): required
    """

    group_name = 'OPR_O38.RESPONSE'
    version = '2.8.1'
    declared_members = (
        Member('ORDER', _OPR_O38_ORDER, 1, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, None, member=Member('ORDER', _OPR_O38_ORDER, 1, 1, None, 'group')),
        )),
    )

    ORDER: List[_OPR_O38_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    model_config = ConfigDict(populate_by_name=True)
