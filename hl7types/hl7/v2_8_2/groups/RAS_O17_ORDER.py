"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: RAS_O17.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTI import CTI
from ..segments.ORC import ORC
from ..segments.PRT import PRT

from .RAS_O17_ADMINISTRATION import RAS_O17_ADMINISTRATION
from .RAS_O17_ENCODING import RAS_O17_ENCODING
from .RAS_O17_ORDER_DETAIL import RAS_O17_ORDER_DETAIL
from .RAS_O17_TIMING import RAS_O17_TIMING

_CTI = CTI
_ORC = ORC
_PRT = PRT
_RAS_O17_ADMINISTRATION = RAS_O17_ADMINISTRATION
_RAS_O17_ENCODING = RAS_O17_ENCODING
_RAS_O17_ORDER_DETAIL = RAS_O17_ORDER_DETAIL
_RAS_O17_TIMING = RAS_O17_TIMING


class RAS_O17_ORDER(HL7Group):
    """HL7 v2 RAS_O17.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[RAS_O17_TIMING]]): optional
        ORDER_DETAIL (Optional[RAS_O17_ORDER_DETAIL]): optional
        ENCODING (Optional[RAS_O17_ENCODING]): optional
        ADMINISTRATION (List[RAS_O17_ADMINISTRATION]): required
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'RAS_O17.ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _RAS_O17_TIMING, 3, 0, None, 'group'),
        Member('ORDER_DETAIL', _RAS_O17_ORDER_DETAIL, 4, 0, 1, 'group'),
        Member('ENCODING', _RAS_O17_ENCODING, 5, 0, 1, 'group'),
        Member('ADMINISTRATION', _RAS_O17_ADMINISTRATION, 6, 1, None, 'group'),
        Member('CTI', _CTI, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _RAS_O17_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 0, 1, member=Member('ORDER_DETAIL', _RAS_O17_ORDER_DETAIL, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('ENCODING', _RAS_O17_ENCODING, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('ADMINISTRATION', _RAS_O17_ADMINISTRATION, 6, 1, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('CTI', _CTI, 7, 0, None, 'segment')),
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

    TIMING: Optional[List[_RAS_O17_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    ORDER_DETAIL: Optional[_RAS_O17_ORDER_DETAIL] = Field(
        default=None,
        title="ORDER_DETAIL",
    )

    ENCODING: Optional[_RAS_O17_ENCODING] = Field(
        default=None,
        title="ENCODING",
    )

    ADMINISTRATION: List[_RAS_O17_ADMINISTRATION] = Field(
        min_length=1,
        title="ADMINISTRATION",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
