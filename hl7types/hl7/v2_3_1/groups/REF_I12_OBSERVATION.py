"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: REF_I12.OBSERVATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBR import OBR

from .REF_I12_RESULTS_NOTES import REF_I12_RESULTS_NOTES

_NTE = NTE
_OBR = OBR
_REF_I12_RESULTS_NOTES = REF_I12_RESULTS_NOTES


class REF_I12_OBSERVATION(HL7Group):
    """HL7 v2 REF_I12.OBSERVATION group.

    Attributes:
        OBR (OBR): OBR - observation request segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        RESULTS_NOTES (Optional[List[REF_I12_RESULTS_NOTES]]): optional
    """

    group_name = 'REF_I12.OBSERVATION'
    version = '2.3.1'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('RESULTS_NOTES', _REF_I12_RESULTS_NOTES, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('RESULTS_NOTES', _REF_I12_RESULTS_NOTES, 3, 0, None, 'group')),
        )),
    )

    OBR: _OBR = Field(
        title="OBR",
        description="OBR - observation request segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    RESULTS_NOTES: Optional[List[_REF_I12_RESULTS_NOTES]] = Field(
        default=None,
        title="RESULTS_NOTES",
    )

    model_config = ConfigDict(populate_by_name=True)
