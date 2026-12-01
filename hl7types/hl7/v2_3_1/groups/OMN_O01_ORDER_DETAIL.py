"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: OMN_O01.ORDER_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.RQ1 import RQ1
from ..segments.RQD import RQD

from .OMN_O01_OBSERVATION import OMN_O01_OBSERVATION

_NTE = NTE
_OMN_O01_OBSERVATION = OMN_O01_OBSERVATION
_RQ1 = RQ1
_RQD = RQD


class OMN_O01_ORDER_DETAIL(HL7Group):
    """HL7 v2 OMN_O01.ORDER_DETAIL group.

    Attributes:
        RQD (RQD): RQD - requisition detail segment, required
        RQ1 (Optional[RQ1]): RQ1 - requisition detail-1 segment, optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
        OBSERVATION (Optional[List[OMN_O01_OBSERVATION]]): optional
    """

    group_name = 'OMN_O01.ORDER_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('RQD', _RQD, 1, 1, 1, 'segment'),
        Member('RQ1', _RQ1, 2, 0, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('OBSERVATION', _OMN_O01_OBSERVATION, 4, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('RQD', _RQD, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, 1, member=Member('RQ1', _RQ1, 2, 0, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('OBSERVATION', _OMN_O01_OBSERVATION, 4, 0, None, 'group')),
        )),
    )

    RQD: _RQD = Field(
        title="RQD",
        description="RQD - requisition detail segment",
    )

    RQ1: Optional[_RQ1] = Field(
        default=None,
        title="RQ1",
        description="RQ1 - requisition detail-1 segment",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    OBSERVATION: Optional[List[_OMN_O01_OBSERVATION]] = Field(
        default=None,
        title="OBSERVATION",
    )

    model_config = ConfigDict(populate_by_name=True)
