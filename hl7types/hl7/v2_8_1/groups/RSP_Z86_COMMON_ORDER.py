"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_Z86.COMMON_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .RSP_Z86_ADMINISTRATION import RSP_Z86_ADMINISTRATION
from .RSP_Z86_DISPENSE import RSP_Z86_DISPENSE
from .RSP_Z86_ENCODED_ORDER import RSP_Z86_ENCODED_ORDER
from .RSP_Z86_GIVE import RSP_Z86_GIVE
from .RSP_Z86_OBSERVATION import RSP_Z86_OBSERVATION
from .RSP_Z86_ORDER_DETAIL import RSP_Z86_ORDER_DETAIL
from .RSP_Z86_TIMING import RSP_Z86_TIMING

_ORC = ORC
_RSP_Z86_ADMINISTRATION = RSP_Z86_ADMINISTRATION
_RSP_Z86_DISPENSE = RSP_Z86_DISPENSE
_RSP_Z86_ENCODED_ORDER = RSP_Z86_ENCODED_ORDER
_RSP_Z86_GIVE = RSP_Z86_GIVE
_RSP_Z86_OBSERVATION = RSP_Z86_OBSERVATION
_RSP_Z86_ORDER_DETAIL = RSP_Z86_ORDER_DETAIL
_RSP_Z86_TIMING = RSP_Z86_TIMING


class RSP_Z86_COMMON_ORDER(HL7Group):
    """HL7 v2 RSP_Z86.COMMON_ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIMING (Optional[List[RSP_Z86_TIMING]]): optional
        ORDER_DETAIL (Optional[RSP_Z86_ORDER_DETAIL]): optional
        ENCODED_ORDER (Optional[RSP_Z86_ENCODED_ORDER]): optional
        DISPENSE (Optional[RSP_Z86_DISPENSE]): optional
        GIVE (Optional[RSP_Z86_GIVE]): optional
        ADMINISTRATION (Optional[RSP_Z86_ADMINISTRATION]): optional
        OBSERVATION (List[RSP_Z86_OBSERVATION]): required
    """

    group_name = 'RSP_Z86.COMMON_ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIMING', _RSP_Z86_TIMING, 2, 0, None, 'group'),
        Member('ORDER_DETAIL', _RSP_Z86_ORDER_DETAIL, 3, 0, 1, 'group'),
        Member('ENCODED_ORDER', _RSP_Z86_ENCODED_ORDER, 4, 0, 1, 'group'),
        Member('DISPENSE', _RSP_Z86_DISPENSE, 5, 0, 1, 'group'),
        Member('GIVE', _RSP_Z86_GIVE, 6, 0, 1, 'group'),
        Member('ADMINISTRATION', _RSP_Z86_ADMINISTRATION, 7, 0, 1, 'group'),
        Member('OBSERVATION', _RSP_Z86_OBSERVATION, 8, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING', _RSP_Z86_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('ORDER_DETAIL', _RSP_Z86_ORDER_DETAIL, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ENCODED_ORDER', _RSP_Z86_ENCODED_ORDER, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('DISPENSE', _RSP_Z86_DISPENSE, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 0, 1, member=Member('GIVE', _RSP_Z86_GIVE, 6, 0, 1, 'group')),
            Particle('member', (1, 7), 0, 1, member=Member('ADMINISTRATION', _RSP_Z86_ADMINISTRATION, 7, 0, 1, 'group')),
            Particle('member', (1, 8), 1, None, member=Member('OBSERVATION', _RSP_Z86_OBSERVATION, 8, 1, None, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIMING: Optional[List[_RSP_Z86_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ORDER_DETAIL: Optional[_RSP_Z86_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODED_ORDER: Optional[_RSP_Z86_ENCODED_ORDER] = Field(
        default=None,
        title="ENCODED_ORDER",
    )

    DISPENSE: Optional[_RSP_Z86_DISPENSE] = Field(
        default=None,
        title="DISPENSE",
    )

    GIVE: Optional[_RSP_Z86_GIVE] = Field(
        default=None,
        title="GIVE",
    )

    ADMINISTRATION: Optional[_RSP_Z86_ADMINISTRATION] = Field(
        default=None,
        title="ADMINISTRATION",
    )

    OBSERVATION: List[_RSP_Z86_OBSERVATION] = Field(
        min_length=1,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
