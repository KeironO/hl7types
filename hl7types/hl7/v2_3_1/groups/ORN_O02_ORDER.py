"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: ORN_O02.ORDER
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NTE import NTE
from ..segments.ORC import ORC
from ..segments.RQ1 import RQ1
from ..segments.RQD import RQD

_NTE = NTE
_ORC = ORC
_RQ1 = RQ1
_RQD = RQD


class ORN_O02_ORDER(HL7Group):
    """HL7 v2 ORN_O02.ORDER group.

    Attributes:
        ORC (ORC): ORC - common order segment, required
        RQD (RQD): RQD - requisition detail segment, required
        RQ1 (Optional[RQ1]): RQ1 - requisition detail-1 segment, optional
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    group_name = 'ORN_O02.ORDER'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 1, 1, 'segment'),
        Member('RQD', _RQD, 2, 1, 1, 'segment'),
        Member('RQ1', _RQ1, 3, 0, 1, 'segment'),
        Member('NTE', _NTE, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('ORC', _ORC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('RQD', _RQD, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('RQ1', _RQ1, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
        )),
    )

    ORC: _ORC = Field(
        title="ORC",
        description="ORC - common order segment",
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

    model_config = ConfigDict(populate_by_name=True)
