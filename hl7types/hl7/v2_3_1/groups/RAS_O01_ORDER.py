"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RAS_O01.ORDER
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

from .RAS_O01_ENCODING import RAS_O01_ENCODING
from .RAS_O01_OBSERVATION import RAS_O01_OBSERVATION
from .RAS_O01_ORDER_DETAIL import RAS_O01_ORDER_DETAIL

_CTI = CTI
_ORC = ORC
_RAS_O01_ENCODING = RAS_O01_ENCODING
_RAS_O01_OBSERVATION = RAS_O01_OBSERVATION
_RAS_O01_ORDER_DETAIL = RAS_O01_ORDER_DETAIL
_RXA = RXA
_RXR = RXR


class RAS_O01_ORDER(HL7Group):
    """HL7 v2 RAS_O01.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        ORDER_DETAIL (Optional[RAS_O01_ORDER_DETAIL]): optional
        ENCODING (Optional[RAS_O01_ENCODING]): optional
        RXA (List[RXA]): RXA - pharmacy/treatment administration segment, required
        RXR (RXR): RXR - pharmacy/treatment route segment, required
        OBSERVATION (Optional[List[RAS_O01_OBSERVATION]]): optional
        CTI (Optional[List[CTI]]): CTI - clinical trial identification segment, optional
    """

    group_name = 'RAS_O01.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('ORDER_DETAIL', _RAS_O01_ORDER_DETAIL, 2, 0, 1, 'group'),
        Member('ENCODING', _RAS_O01_ENCODING, 3, 0, 1, 'group'),
        Member('RXA', _RXA, 4, 1, None, 'segment'),
        Member('RXR', _RXR, 5, 1, 1, 'segment'),
        Member('OBSERVATION', _RAS_O01_OBSERVATION, 6, 0, None, 'group'),
        Member('CTI', _CTI, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('ORDER_DETAIL', _RAS_O01_ORDER_DETAIL, 2, 0, 1, 'group')),
            Particle('member', (1, 3), 0, 1, member=Member('ENCODING', _RAS_O01_ENCODING, 3, 0, 1, 'group')),
            Particle('member', (1, 4), 1, None, member=Member('RXA', _RXA, 4, 1, None, 'segment')),
            Particle('member', (1, 5), 1, 1, member=Member('RXR', _RXR, 5, 1, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('OBSERVATION', _RAS_O01_OBSERVATION, 6, 0, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('CTI', _CTI, 7, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
    )

    ORDER_DETAIL: Optional[_RAS_O01_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODING: Optional[_RAS_O01_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    RXA: List[_RXA] = Field(
        min_length=1,
        title="RXA",
        description="RXA - pharmacy/treatment administration segment",
    )

    RXR: _RXR = Field(
        title="RXR",
        description="RXR - pharmacy/treatment route segment",
    )

    OBSERVATION: Optional[List[_RAS_O01_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="CTI - clinical trial identification segment",
    )

    model_config = ConfigDict(populate_by_name=True)
