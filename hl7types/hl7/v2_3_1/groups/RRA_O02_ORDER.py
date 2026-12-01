"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RRA_O02.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .RRA_O02_ADMINISTRATION import RRA_O02_ADMINISTRATION

_ORC = ORC
_RRA_O02_ADMINISTRATION = RRA_O02_ADMINISTRATION


class RRA_O02_ORDER(HL7Group):
    """HL7 v2 RRA_O02.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        ADMINISTRATION (Optional[RRA_O02_ADMINISTRATION]): optional
    """

    group_name = 'RRA_O02.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ADMINISTRATION', _RRA_O02_ADMINISTRATION, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ADMINISTRATION', _RRA_O02_ADMINISTRATION, 2, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    ADMINISTRATION: Optional[_RRA_O02_ADMINISTRATION] = Field(
        default=None,
        title="ADMINISTRATION",
    )

    model_config = ConfigDict(populate_by_name=True)
