"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: MFR_M05.MF_QUERY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.LCC import LCC
from ..segments.LCH import LCH
from ..segments.LDP import LDP
from ..segments.LOC import LOC
from ..segments.LRL import LRL
from ..segments.MFE import MFE

_LCC = LCC
_LCH = LCH
_LDP = LDP
_LOC = LOC
_LRL = LRL
_MFE = MFE


class MFR_M05_MF_QUERY(HL7Group):
    """HL7 v2 MFR_M05.MF_QUERY group.

    Attributes:
        MFE (MFE): Master File Entry, required
        LOC (LOC): Location Identification, required
        LCH (Optional[List[LCH]]): Location Characteristic, optional
        LRL (Optional[List[LRL]]): Location Relationship, optional
        LDP (List[LDP]): Location Department, required
        LCC (Optional[List[LCC]]): Location Charge Code, optional
    """

    group_name = 'MFR_M05.MF_QUERY'
    version = '2.5.1'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('LOC', _LOC, 2, 1, 1, 'segment'),
        Member('LCH', _LCH, 3, 0, None, 'segment'),
        Member('LRL', _LRL, 4, 0, None, 'segment'),
        Member('LDP', _LDP, 5, 1, None, 'segment'),
        Member('LCC', _LCC, 6, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('LOC', _LOC, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('LCH', _LCH, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('LRL', _LRL, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 1, None, member=Member('LDP', _LDP, 5, 1, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('LCH', _LCH, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('LCC', _LCC, 7, 0, None, 'segment')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    LOC: _LOC = Field(
        title="LOC",
        description="Location Identification",
    )

    LCH: Optional[List[_LCH]] = Field(
        default=None,
        title="LCH",
        description="Location Characteristic",
    )

    LRL: Optional[List[_LRL]] = Field(
        default=None,
        title="LRL",
        description="Location Relationship",
    )

    LDP: List[_LDP] = Field(
        min_length=1,
        title="LDP",
        description="Location Department",
    )

    LCC: Optional[List[_LCC]] = Field(
        default=None,
        title="LCC",
        description="Location Charge Code",
    )

    model_config = ConfigDict(populate_by_name=True)
