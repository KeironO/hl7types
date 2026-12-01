"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RRD_O02.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .RRD_O02_DISPENSE import RRD_O02_DISPENSE

_ORC = ORC
_RRD_O02_DISPENSE = RRD_O02_DISPENSE


class RRD_O02_ORDER(HL7Group):
    """HL7 v2 RRD_O02.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        DISPENSE (Optional[RRD_O02_DISPENSE]): optional
    """

    group_name = 'RRD_O02.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('DISPENSE', _RRD_O02_DISPENSE, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('DISPENSE', _RRD_O02_DISPENSE, 2, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    DISPENSE: Optional[_RRD_O02_DISPENSE] = Field(
        default=None,
        title="DISPENSE",
    )

    model_config = ConfigDict(populate_by_name=True)
