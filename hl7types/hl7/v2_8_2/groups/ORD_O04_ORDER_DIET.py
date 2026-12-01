"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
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
from ..segments.PRT import PRT

from .ORD_O04_TIMING_DIET import ORD_O04_TIMING_DIET

_NTE = NTE
_ODS = ODS
_ORC = ORC
_ORD_O04_TIMING_DIET = ORD_O04_TIMING_DIET
_PRT = PRT


class ORD_O04_ORDER_DIET(HL7Group):
    """HL7 v2 ORD_O04.ORDER_DIET group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING_DIET (Optional[List[ORD_O04_TIMING_DIET]]): optional
        ODS (Optional[List[ODS]]): Dietary Orders, Supplements, and Preferences, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'ORD_O04.ORDER_DIET'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING_DIET', _ORD_O04_TIMING_DIET, 3, 0, None, 'group'),
        Member('ODS', _ODS, 4, 0, None, 'segment'),
        Member('NTE', _NTE, 5, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING_DIET', _ORD_O04_TIMING_DIET, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, None, member=Member('ODS', _ODS, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('NTE', _NTE, 5, 0, None, 'segment')),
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

    TIMING_DIET: Optional[List[_ORD_O04_TIMING_DIET]] = Field(
        default=None,
        title="TIMING_DIET",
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
