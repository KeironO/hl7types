"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: MFN_M11.MF_TEST_CALC_DETAIL
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.OM2 import OM2
from ..segments.OM6 import OM6

_OM2 = OM2
_OM6 = OM6


class MFN_M11_MF_TEST_CALC_DETAIL(HL7Group):
    """HL7 v2 MFN_M11.MF_TEST_CALC_DETAIL group.

    Attributes:
        OM6 (OM6): OM6 - Observations that are calculated from other observations segment, required
        OM2 (OM2): OM2 - numeric observation segment, required
    """

    group_name = 'MFN_M11.MF_TEST_CALC_DETAIL'
    version = '2.3.1'
    declared_members = (
        Member('OM6', _OM6, 1, 1, 1, 'segment'),
        Member('OM2', _OM2, 2, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('OM6', _OM6, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OM2', _OM2, 2, 1, 1, 'segment')),
        )),
    )

    OM6: _OM6 = Field(
        title="OM6",
        description=(
            "OM6 - Observations that are calculated from other observations "
            "segment"
        ),
    )

    OM2: _OM2 = Field(
        title="OM2",
        description="OM2 - numeric observation segment",
    )

    model_config = ConfigDict(populate_by_name=True)
