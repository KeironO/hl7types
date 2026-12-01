"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RDR_RDR.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .RDR_RDR_DISPENSE import RDR_RDR_DISPENSE
from .RDR_RDR_ENCODING import RDR_RDR_ENCODING
from .RDR_RDR_TIMING import RDR_RDR_TIMING

_ORC = ORC
_RDR_RDR_DISPENSE = RDR_RDR_DISPENSE
_RDR_RDR_ENCODING = RDR_RDR_ENCODING
_RDR_RDR_TIMING = RDR_RDR_TIMING


class RDR_RDR_ORDER(HL7Group):
    """HL7 v2 RDR_RDR.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIMING (Optional[List[RDR_RDR_TIMING]]): optional
        ENCODING (Optional[RDR_RDR_ENCODING]): optional
        DISPENSE (List[RDR_RDR_DISPENSE]): required
    """

    group_name = 'RDR_RDR.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIMING', _RDR_RDR_TIMING, 2, 0, None, 'group'),
        Member('ENCODING', _RDR_RDR_ENCODING, 3, 0, 1, 'group'),
        Member('DISPENSE', _RDR_RDR_DISPENSE, 4, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING', _RDR_RDR_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('ENCODING', _RDR_RDR_ENCODING, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('DISPENSE', _RDR_RDR_DISPENSE, 4, 1, None, 'group')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIMING: Optional[List[_RDR_RDR_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ENCODING: Optional[_RDR_RDR_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    DISPENSE: List[_RDR_RDR_DISPENSE] = Field(
        min_length=1,
        title="DISPENSE",
    )

    model_config = ConfigDict(populate_by_name=True)
