"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: OMD_O01.ORDER_DIET
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .OMD_O01_DIET import OMD_O01_DIET

_OMD_O01_DIET = OMD_O01_DIET
_ORC = ORC


class OMD_O01_ORDER_DIET(HL7Group):
    """HL7 v2 OMD_O01.ORDER_DIET group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        DIET (Optional[OMD_O01_DIET]): optional
    """

    group_name = 'OMD_O01.ORDER_DIET'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('DIET', _OMD_O01_DIET, 2, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('DIET', _OMD_O01_DIET, 2, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    DIET: Optional[_OMD_O01_DIET] = Field(
        default=None,
        title="DIET",
    )

    model_config = ConfigDict(populate_by_name=True)
