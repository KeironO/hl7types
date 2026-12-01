"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RRD_O14.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .RRD_O14_DISPENSE import RRD_O14_DISPENSE
from .RRD_O14_TIMING import RRD_O14_TIMING

_ORC = ORC
_PRT = PRT
_RRD_O14_DISPENSE = RRD_O14_DISPENSE
_RRD_O14_TIMING = RRD_O14_TIMING


class RRD_O14_ORDER(HL7Group):
    """HL7 v2 RRD_O14.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[RRD_O14_TIMING]]): optional
        DISPENSE (Optional[RRD_O14_DISPENSE]): optional
    """

    group_name = 'RRD_O14.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _RRD_O14_TIMING, 3, 0, None, 'group'),
        Member('DISPENSE', _RRD_O14_DISPENSE, 4, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _RRD_O14_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('DISPENSE', _RRD_O14_DISPENSE, 4, 0, 1, 'group')),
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

    TIMING: Optional[List[_RRD_O14_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    DISPENSE: Optional[_RRD_O14_DISPENSE] = Field(
        default=None,
        title="DISPENSE",
    )

    model_config = ConfigDict(populate_by_name=True)
