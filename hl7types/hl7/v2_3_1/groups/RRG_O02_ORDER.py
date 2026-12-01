"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RRG_O02.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .RRG_O02_GIVE import RRG_O02_GIVE

_ORC = ORC
_RRG_O02_GIVE = RRG_O02_GIVE


class RRG_O02_ORDER(HL7Group):
    """HL7 v2 RRG_O02.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        GIVE (Optional[RRG_O02_GIVE]): optional
    """

    group_name = 'RRG_O02.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('GIVE', _RRG_O02_GIVE, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('GIVE', _RRG_O02_GIVE, 2, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    GIVE: Optional[_RRG_O02_GIVE] = Field(
        default=None,
        title="GIVE",
    )

    model_config = ConfigDict(populate_by_name=True)
