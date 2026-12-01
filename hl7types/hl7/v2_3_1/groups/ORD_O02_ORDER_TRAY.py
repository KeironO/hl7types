"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ORD_O02.ORDER_TRAY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.ODT import ODT
from ..segments.ORC import ORC

_NTE = NTE
_ODT = ODT
_ORC = ORC


class ORD_O02_ORDER_TRAY(HL7Group):
    """HL7 v2 ORD_O02.ORDER_TRAY group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        ODT (Optional[List[ODT]]): ODT - diet tray instructions segment, optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    group_name = 'ORD_O02.ORDER_TRAY'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ODT', _ODT, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('ODT', _ODT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    ODT: Optional[List[_ODT]] = Field(
        default=None,
        title="ODT",
        description="ODT - diet tray instructions segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
