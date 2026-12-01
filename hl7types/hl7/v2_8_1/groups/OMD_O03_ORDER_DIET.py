"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMD_O03.ORDER_DIET
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .OMD_O03_DIET import OMD_O03_DIET
from .OMD_O03_TIMING_DIET import OMD_O03_TIMING_DIET

_OMD_O03_DIET = OMD_O03_DIET
_OMD_O03_TIMING_DIET = OMD_O03_TIMING_DIET
_ORC = ORC
_PRT = PRT


class OMD_O03_ORDER_DIET(HL7Group):
    """HL7 v2 OMD_O03.ORDER_DIET group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING_DIET (Optional[List[OMD_O03_TIMING_DIET]]): optional
        DIET (Optional[OMD_O03_DIET]): optional
    """

    group_name = 'OMD_O03.ORDER_DIET'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING_DIET', _OMD_O03_TIMING_DIET, 3, 0, None, 'group'),
        Member('DIET', _OMD_O03_DIET, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING_DIET', _OMD_O03_TIMING_DIET, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('DIET', _OMD_O03_DIET, 4, 0, 1, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    TIMING_DIET: Optional[List[_OMD_O03_TIMING_DIET]] = Field(
        default=None,
        title="TIMING_DIET",
    )

    DIET: Optional[_OMD_O03_DIET] = Field(
        default=None,
        title="DIET",
    )

    model_config = ConfigDict(populate_by_name=True)
