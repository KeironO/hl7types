"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RGV_O01.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .RGV_O01_ENCODING import RGV_O01_ENCODING
from .RGV_O01_GIVE import RGV_O01_GIVE
from .RGV_O01_ORDER_DETAIL import RGV_O01_ORDER_DETAIL

_ORC = ORC
_RGV_O01_ENCODING = RGV_O01_ENCODING
_RGV_O01_GIVE = RGV_O01_GIVE
_RGV_O01_ORDER_DETAIL = RGV_O01_ORDER_DETAIL


class RGV_O01_ORDER(HL7Group):
    """HL7 v2 RGV_O01.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        ORDER_DETAIL (Optional[RGV_O01_ORDER_DETAIL]): optional
        ENCODING (Optional[RGV_O01_ENCODING]): optional
        GIVE (List[RGV_O01_GIVE]): required
    """

    group_name = 'RGV_O01.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL', _RGV_O01_ORDER_DETAIL, 2, 0, 1, 'group'),
        Member('ENCODING', _RGV_O01_ENCODING, 3, 0, 1, 'group'),
        Member('GIVE', _RGV_O01_GIVE, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL', _RGV_O01_ORDER_DETAIL, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('ENCODING', _RGV_O01_ENCODING, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('GIVE', _RGV_O01_GIVE, 4, 1, None, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    ORDER_DETAIL: Optional[_RGV_O01_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODING: Optional[_RGV_O01_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    GIVE: List[_RGV_O01_GIVE] = Field(
        min_length=1,
        title="GIVE",
    )

    model_config = ConfigDict(populate_by_name=True)
