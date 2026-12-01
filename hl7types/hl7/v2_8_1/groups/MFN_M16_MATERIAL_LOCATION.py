"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: MFN_M16.MATERIAL_LOCATION
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ILT import ILT
from ..segments.IVT import IVT
from ..segments.NTE import NTE

_ILT = ILT
_IVT = IVT
_NTE = NTE


class MFN_M16_MATERIAL_LOCATION(HL7Group):
    """HL7 v2 MFN_M16.MATERIAL_LOCATION group.

    Attributes:
        IVT (IVT): Material Location, required
        ILT (Optional[List[ILT]]): Material Lot, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'MFN_M16.MATERIAL_LOCATION'
    version = '2.8.1'
    declared_members = (
        Member('IVT', _IVT, 1, 1, 1, 'segment'),
        Member('ILT', _ILT, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('IVT', _IVT, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('ILT', _ILT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
        )),
    )

    IVT: _IVT = Field(
        title="IVT",
        description="Material Location",
    )

    ILT: Optional[List[_ILT]] = Field(
        default=None,
        title="ILT",
        description="Material Lot",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
