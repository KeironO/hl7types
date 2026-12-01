"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: BTS_O31.PRODUCT_STATUS
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.BTX import BTX
from ..segments.NTE import NTE

_BTX = BTX
_NTE = NTE


class BTS_O31_PRODUCT_STATUS(HL7Group):
    """HL7 v2 BTS_O31.PRODUCT_STATUS group.

    Attributes:
        BTX (BTX): Blood Product Transfusion/Disposition, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'BTS_O31.PRODUCT_STATUS'
    version = '2.8.2'
    declared_members = (
        Member('BTX', _BTX, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('BTX', _BTX, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
        )),
    )

    BTX: _BTX = Field(
        title="BTX",
        description="Blood Product Transfusion/Disposition",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
