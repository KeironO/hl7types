"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: OMN_O01.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BLG import BLG
from ..segments.ORC import ORC

from .OMN_O01_ORDER_DETAIL import OMN_O01_ORDER_DETAIL

_BLG = BLG
_OMN_O01_ORDER_DETAIL = OMN_O01_ORDER_DETAIL
_ORC = ORC


class OMN_O01_ORDER(HL7Group):
    """HL7 v2 OMN_O01.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        ORDER_DETAIL (Optional[OMN_O01_ORDER_DETAIL]): optional
        BLG (Optional[BLG]): BLG - billing segment, optional
    """

    group_name = 'OMN_O01.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL', _OMN_O01_ORDER_DETAIL, 2, 0, 1, 'group'),
        Member('BLG', _BLG, 3, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL', _OMN_O01_ORDER_DETAIL, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('BLG', _BLG, 3, 0, 1, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    ORDER_DETAIL: Optional[_OMN_O01_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    BLG: Optional[_BLG] = Field(
        default=None,
        title="BLG",
        description="BLG - billing segment",
    )

    model_config = ConfigDict(populate_by_name=True)
