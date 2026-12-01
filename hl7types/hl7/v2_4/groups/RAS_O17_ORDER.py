"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: RAS_O17.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.ORC import ORC
from ..segments.RXA import RXA
from ..segments.RXR import RXR

from .RAS_O17_ENCODING import RAS_O17_ENCODING
from .RAS_O17_OBSERVATION import RAS_O17_OBSERVATION
from .RAS_O17_ORDER_DETAIL import RAS_O17_ORDER_DETAIL

_CTI = CTI
_ORC = ORC
_RAS_O17_ENCODING = RAS_O17_ENCODING
_RAS_O17_OBSERVATION = RAS_O17_OBSERVATION
_RAS_O17_ORDER_DETAIL = RAS_O17_ORDER_DETAIL
_RXA = RXA
_RXR = RXR


class RAS_O17_ORDER(HL7Group):
    """HL7 v2 RAS_O17.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        ORDER_DETAIL (Optional[RAS_O17_ORDER_DETAIL]): optional
        ENCODING (Optional[RAS_O17_ENCODING]): optional
        RXA (List[RXA]): Pharmacy/Treatment Administration, required
        RXR (RXR): Pharmacy/Treatment Route, required
        OBSERVATION (Optional[List[RAS_O17_OBSERVATION]]): optional
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'RAS_O17.ORDER'
    version = '2.4'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL', _RAS_O17_ORDER_DETAIL, 2, 0, 1, 'group'),
        Member('ENCODING', _RAS_O17_ENCODING, 3, 0, 1, 'group'),
        Member('RXA', _RXA, 4, 1, None, 'segment'),
        Member('RXR', _RXR, 5, 1, 1, 'segment'),
        Member('OBSERVATION', _RAS_O17_OBSERVATION, 6, 0, None, 'group'),
        Member('CTI', _CTI, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL', _RAS_O17_ORDER_DETAIL, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('ENCODING', _RAS_O17_ENCODING, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('RXA', _RXA, 4, 1, None, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('RXR', _RXR, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('OBSERVATION', _RAS_O17_OBSERVATION, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('CTI', _CTI, 7, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    ORDER_DETAIL: Optional[_RAS_O17_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODING: Optional[_RAS_O17_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    RXA: List[_RXA] = Field(
        min_length=1,
        title="RXA",
        description="Pharmacy/Treatment Administration",
    )

    RXR: _RXR = Field(
        title="RXR",
        description="Pharmacy/Treatment Route",
    )

    OBSERVATION: Optional[List[_RAS_O17_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
