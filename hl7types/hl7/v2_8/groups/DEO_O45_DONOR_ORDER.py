"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8
Class: DEO_O45.DONOR_ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBR import OBR

from .DEO_O45_DONOR_OBSERVATION import DEO_O45_DONOR_OBSERVATION

_DEO_O45_DONOR_OBSERVATION = DEO_O45_DONOR_OBSERVATION
_NTE = NTE
_OBR = OBR


class DEO_O45_DONOR_ORDER(HL7Group):
    """HL7 v2 DEO_O45.DONOR_ORDER group.

    Attributes:
        OBR (OBR): Observation Request, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        DONOR_OBSERVATION (Optional[List[DEO_O45_DONOR_OBSERVATION]]): optional
    """

    group_name = 'DEO_O45.DONOR_ORDER'
    version = '2.8'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('DONOR_OBSERVATION', _DEO_O45_DONOR_OBSERVATION, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('DONOR_OBSERVATION', _DEO_O45_DONOR_OBSERVATION, 3, 0, None, 'group')),
        )),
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

    DONOR_OBSERVATION: Optional[List[_DEO_O45_DONOR_OBSERVATION]] = Field(
        default=None,
        title="DONOR_OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
