"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: RQA_I08.OBSERVATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.OBR import OBR

from .RQA_I08_RESULTS import RQA_I08_RESULTS

_NTE = NTE
_OBR = OBR
_RQA_I08_RESULTS = RQA_I08_RESULTS


class RQA_I08_OBSERVATION(HL7Group):
    """HL7 v2 RQA_I08.OBSERVATION group.

    Attributes:
        OBR (OBR): OBR - observation request segment, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        RESULTS (Optional[List[RQA_I08_RESULTS]]): optional
    """

    group_name = 'RQA_I08.OBSERVATION'
    version = '2.3.1'
    declared_members = (
        Member('OBR', _OBR, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('RESULTS', _RQA_I08_RESULTS, 3, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OBR', _OBR, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('RESULTS', _RQA_I08_RESULTS, 3, 0, None, 'group')),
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

    RESULTS: Optional[List[_RQA_I08_RESULTS]] = Field(
        default=None,
        title="RESULTS",
    )

    model_config = ConfigDict(populate_by_name=True)
