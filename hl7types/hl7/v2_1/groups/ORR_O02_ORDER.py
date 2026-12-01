"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.1
Class: ORR_O02.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.ORC import ORC

from .ORR_O02_ORDER_DETAIL import ORR_O02_ORDER_DETAIL

_NTE = NTE
_ORC = ORC
_ORR_O02_ORDER_DETAIL = ORR_O02_ORDER_DETAIL


class ORR_O02_ORDER(HL7Group):
    """HL7 v2 ORR_O02.ORDER group.

    Attributes:
        ORC (ORC): COMMON ORDER, required
        ORDER_DETAIL (Optional[ORR_O02_ORDER_DETAIL]): optional
        NTE (Optional[List[NTE]]): NOTES AND COMMENTS, optional
    """

    group_name = 'ORR_O02.ORDER'
    version = '2.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL', _ORR_O02_ORDER_DETAIL, 2, 0, 1, 'group'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL', _ORR_O02_ORDER_DETAIL, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="COMMON ORDER",
    )

    ORDER_DETAIL: Optional[_ORR_O02_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NOTES AND COMMENTS",
    )

    model_config = ConfigDict(populate_by_name=True)
