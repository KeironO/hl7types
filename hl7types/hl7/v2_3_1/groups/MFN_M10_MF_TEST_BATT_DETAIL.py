"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: MFN_M10.MF_TEST_BATT_DETAIL
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OM4 import OM4
from ..segments.OM5 import OM5

_OM4 = OM4
_OM5 = OM5


class MFN_M10_MF_TEST_BATT_DETAIL(HL7Group):
    """HL7 v2 MFN_M10.MF_TEST_BATT_DETAIL group.

    Attributes:
        OM5 (OM5): OM5 - observation batteries (sets)  segment, required
        OM4 (Optional[List[OM4]]): OM4 - observations that require specimens segment, optional
    """

    group_name = 'MFN_M10.MF_TEST_BATT_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('OM5', _OM5, 1, 1, 1, 'segment'),
        Member('OM4', _OM4, 2, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OM5', _OM5, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('OM4', _OM4, 2, 0, None, 'segment')),
        )),
    )

    OM5: _OM5 = Field(
        title="OM5",
        description="OM5 - observation batteries (sets)  segment",
    )

    OM4: Optional[List[_OM4]] = Field(
        default=None,
        title="OM4",
        description="OM4 - observations that require specimens segment",
    )

    model_config = ConfigDict(populate_by_name=True)
