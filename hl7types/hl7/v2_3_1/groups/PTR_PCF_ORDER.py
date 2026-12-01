"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: PTR_PCF.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .PTR_PCF_ORDER_DETAIL import PTR_PCF_ORDER_DETAIL

_ORC = ORC
_PTR_PCF_ORDER_DETAIL = PTR_PCF_ORDER_DETAIL


class PTR_PCF_ORDER(HL7Group):
    """HL7 v2 PTR_PCF.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        ORDER_DETAIL (Optional[PTR_PCF_ORDER_DETAIL]): optional
    """

    group_name = 'PTR_PCF.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL', _PTR_PCF_ORDER_DETAIL, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL', _PTR_PCF_ORDER_DETAIL, 2, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    ORDER_DETAIL: Optional[_PTR_PCF_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
