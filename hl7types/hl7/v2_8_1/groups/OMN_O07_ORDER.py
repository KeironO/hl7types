"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: OMN_O07.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BLG import BLG
from ..segments.NTE import NTE
from ..segments.ORC import ORC
from ..segments.PRT import PRT
from ..segments.RQ1 import RQ1
from ..segments.RQD import RQD

from .OMN_O07_OBSERVATION import OMN_O07_OBSERVATION
from .OMN_O07_TIMING import OMN_O07_TIMING

_BLG = BLG
_NTE = NTE
_OMN_O07_OBSERVATION = OMN_O07_OBSERVATION
_OMN_O07_TIMING = OMN_O07_TIMING
_ORC = ORC
_PRT = PRT
_RQ1 = RQ1
_RQD = RQD


class OMN_O07_ORDER(HL7Group):
    """HL7 v2 OMN_O07.ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        PRT (Optional[List[PRT]]): Participation Information, optional
        TIMING (Optional[List[OMN_O07_TIMING]]): optional
        RQD (RQD): Requisition Detail, required
        RQ1 (Optional[RQ1]): Requisition Detail-1, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        OBSERVATION (Optional[List[OMN_O07_OBSERVATION]]): optional
        BLG (Optional[BLG]): Billing, optional
    """

    group_name = 'OMN_O07.ORDER'
    version = '2.8.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('PRT', _PRT, 2, 0, None, 'segment'),
        Member('TIMING', _OMN_O07_TIMING, 3, 0, None, 'group'),
        Member('RQD', _RQD, 4, 1, 1, 'segment'),
        Member('RQ1', _RQ1, 5, 0, 1, 'segment'),
        Member('NTE', _NTE, 6, 0, None, 'segment'),
        Member('OBSERVATION', _OMN_O07_OBSERVATION, 7, 0, None, 'group'),
        Member('BLG', _BLG, 8, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRT', _PRT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('TIMING', _OMN_O07_TIMING, 3, 0, None, 'group')),
            Particle('member', (1, 4), 1, 1, member=Member('RQD', _RQD, 4, 1, 1, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('RQ1', _RQ1, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('NTE', _NTE, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('OBSERVATION', _OMN_O07_OBSERVATION, 7, 0, None, 'group')),
            Particle('member', (1, 8), 0, 1, member=Member('BLG', _BLG, 8, 0, 1, 'segment')),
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

    TIMING: Optional[List[_OMN_O07_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    RQD: _RQD = Field(
        title="RQD",
        description="Requisition Detail",
    )

    RQ1: Optional[_RQ1] = Field(
        default=None,
        title="RQ1",
        description="Requisition Detail-1",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    OBSERVATION: Optional[List[_OMN_O07_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    BLG: Optional[_BLG] = Field(
        default=None,
        title="BLG",
        description="Billing",
    )

    model_config = ConfigDict(populate_by_name=True)
