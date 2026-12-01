"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: BPS_O29.PRODUCT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BPX import BPX
from ..segments.NTE import NTE

_BPX = BPX
_NTE = NTE


class BPS_O29_PRODUCT(HL7Group):
    """HL7 v2 BPS_O29.PRODUCT group.

    Attributes:
        BPX (BPX): Blood product dispense status, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'BPS_O29.PRODUCT'
    version = '2.7.1'
    declared_members = (
        Member('BPX', _BPX, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('BPX', _BPX, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    BPX: _BPX = Field(
        title="BPX",
        description="Blood product dispense status",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
