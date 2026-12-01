"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: DPR_O48.BLOOD_UNIT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BUI import BUI
from ..segments.NTE import NTE

_BUI = BUI
_NTE = NTE


class DPR_O48_BLOOD_UNIT(HL7Group):
    """HL7 v2 DPR_O48.BLOOD_UNIT group.

    Attributes:
        BUI (Optional[List[BUI]]): Blood Unit Information, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'DPR_O48.BLOOD_UNIT'
    version = '2.8.1'
    declared_members = (
        Member('BUI', _BUI, 1, 0, None, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, None, member=Member('BUI', _BUI, 1, 0, None, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    BUI: Optional[List[_BUI]] = Field(
        default=None,
        title="BUI",
        description="Blood Unit Information",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
