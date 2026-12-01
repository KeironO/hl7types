"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: ORD_O04.ORDER_DIET
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.ODS import ODS
from ..segments.ORC import ORC

_NTE = NTE
_ODS = ODS
_ORC = ORC


class ORD_O04_ORDER_DIET(HL7Group):
    """HL7 v2 ORD_O04.ORDER_DIET group.

    Attributes:
        ORC (ORC): Common Order, required
        ODS (Optional[List[ODS]]): Dietary Orders, Supplements, and Preferences, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'ORD_O04.ORDER_DIET'
    version = '2.4'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ODS', _ODS, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('ODS', _ODS, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    ODS: Optional[List[_ODS]] = Field(
        default=None,
        title="ODS",
        description="Dietary Orders, Supplements, and Preferences",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
