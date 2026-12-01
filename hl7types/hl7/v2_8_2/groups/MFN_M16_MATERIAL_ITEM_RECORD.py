"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MFN_M16.MATERIAL_ITEM_RECORD
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ITM import ITM
from ..segments.MFE import MFE
from ..segments.NTE import NTE

from .MFN_M16_MATERIAL_LOCATION import MFN_M16_MATERIAL_LOCATION
from .MFN_M16_PURCHASING_VENDOR import MFN_M16_PURCHASING_VENDOR
from .MFN_M16_STERILIZATION import MFN_M16_STERILIZATION

_ITM = ITM
_MFE = MFE
_MFN_M16_MATERIAL_LOCATION = MFN_M16_MATERIAL_LOCATION
_MFN_M16_PURCHASING_VENDOR = MFN_M16_PURCHASING_VENDOR
_MFN_M16_STERILIZATION = MFN_M16_STERILIZATION
_NTE = NTE


class MFN_M16_MATERIAL_ITEM_RECORD(HL7Group):
    """HL7 v2 MFN_M16.MATERIAL_ITEM_RECORD group.

    Attributes:
        MFE (MFE): Master File Entry, required
        ITM (ITM): Material Item, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        STERILIZATION (Optional[List[MFN_M16_STERILIZATION]]): optional
        PURCHASING_VENDOR (Optional[List[MFN_M16_PURCHASING_VENDOR]]): optional
        MATERIAL_LOCATION (Optional[List[MFN_M16_MATERIAL_LOCATION]]): optional
    """

    group_name = 'MFN_M16.MATERIAL_ITEM_RECORD'
    version = '2.8.2'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('ITM', _ITM, 2, 1, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('STERILIZATION', _MFN_M16_STERILIZATION, 4, 0, None, 'group'),
        Member('PURCHASING_VENDOR', _MFN_M16_PURCHASING_VENDOR, 5, 0, None, 'group'),
        Member('MATERIAL_LOCATION', _MFN_M16_MATERIAL_LOCATION, 6, 0, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('ITM', _ITM, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('STERILIZATION', _MFN_M16_STERILIZATION, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, None, member=Member('PURCHASING_VENDOR', _MFN_M16_PURCHASING_VENDOR, 5, 0, None, 'group')),
            Particle('member', (1, 6), 0, None, member=Member('MATERIAL_LOCATION', _MFN_M16_MATERIAL_LOCATION, 6, 0, None, 'group')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    ITM: _ITM = Field(
        title="ITM",
        description="Material Item",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    STERILIZATION: Optional[List[_MFN_M16_STERILIZATION]] = Field(
        default=None,
        title="STERILIZATION",
    )

    PURCHASING_VENDOR: Optional[List[_MFN_M16_PURCHASING_VENDOR]] = Field(
        default=None,
        title="PURCHASING_VENDOR",
    )

    MATERIAL_LOCATION: Optional[List[_MFN_M16_MATERIAL_LOCATION]] = Field(
        default=None,
        title="MATERIAL_LOCATION",
    )

    model_config = ConfigDict(populate_by_name=True)
