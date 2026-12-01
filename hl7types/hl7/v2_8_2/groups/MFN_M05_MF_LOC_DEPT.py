"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MFN_M05.MF_LOC_DEPT
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.LCC import LCC
from ..segments.LCH import LCH
from ..segments.LDP import LDP

_LCC = LCC
_LCH = LCH
_LDP = LDP


class MFN_M05_MF_LOC_DEPT(HL7Group):
    """HL7 v2 MFN_M05.MF_LOC_DEPT group.

    Attributes:
        LDP (LDP): Location Department, required
        LCH (Optional[List[LCH]]): Location Characteristic, optional
        LCC (Optional[List[LCC]]): Location Charge Code, optional
    """

    group_name = 'MFN_M05.MF_LOC_DEPT'
    version = '2.8.2'
    declared_members = (
        Member('LDP', _LDP, 1, 1, 1, 'segment'),
        Member('LCH', _LCH, 2, 0, None, 'segment'),
        Member('LCC', _LCC, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('LDP', _LDP, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('LCH', _LCH, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('LCC', _LCC, 3, 0, None, 'segment')),
        )),
    )

    LDP: _LDP = Field(
        title="LDP",
        description="Location Department",
    )

    LCH: Optional[List[_LCH]] = Field(
        default=None,
        title="LCH",
        description="Location Characteristic",
    )

    LCC: Optional[List[_LCC]] = Field(
        default=None,
        title="LCC",
        description="Location Charge Code",
    )

    model_config = ConfigDict(populate_by_name=True)
