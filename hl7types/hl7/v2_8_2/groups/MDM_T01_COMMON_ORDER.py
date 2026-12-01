"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MDM_T01.COMMON_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC

from .MDM_T01_TIMING import MDM_T01_TIMING

_MDM_T01_TIMING = MDM_T01_TIMING
_NTE = NTE
_OBR = OBR
_ORC = ORC


class MDM_T01_COMMON_ORDER(HL7Group):
    """HL7 v2 MDM_T01.COMMON_ORDER group.

    Attributes:
        ORC (ORC): Common Order, required
        TIMING (Optional[List[MDM_T01_TIMING]]): optional
        OBR (OBR): Observation Request, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'MDM_T01.COMMON_ORDER'
    version = '2.8.2'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('TIMING', _MDM_T01_TIMING, 2, 0, None, 'group'),
        Member('OBR', _OBR, 3, 1, 1, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('TIMING', _MDM_T01_TIMING, 2, 0, None, 'group')),
            Particle('member', (1, 3), 1, 1, member=Member('OBR', _OBR, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="Common Order",
    )

    TIMING: Optional[List[_MDM_T01_TIMING]] = Field(
        default=None,
        title="TIMING",
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
