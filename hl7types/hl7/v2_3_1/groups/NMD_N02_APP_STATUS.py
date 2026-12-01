"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: NMD_N02.APP_STATUS
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.NSC import NSC
from ..segments.NTE import NTE

_NSC = NSC
_NTE = NTE


class NMD_N02_APP_STATUS(HL7Group):
    """HL7 v2 NMD_N02.APP_STATUS group.

    Attributes:
        NSC (NSC): Application status change, required
        NTE (Optional[List[NTE]]): NTE - notes and comments segment, optional
    """

    group_name = 'NMD_N02.APP_STATUS'
    version = '2.3.1'
    declared_members = (
        Member('NSC', _NSC, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('NSC', _NSC, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    NSC: _NSC = Field(
        title="NSC",
        description="Application status change",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="NTE - notes and comments segment",
    )

    model_config = ConfigDict(populate_by_name=True)
