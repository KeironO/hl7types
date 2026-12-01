"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: MFN_M04.MF_CDM
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CDM import CDM
from ..segments.MFE import MFE
from ..segments.NTE import NTE
from ..segments.PRC import PRC

_CDM = CDM
_MFE = MFE
_NTE = NTE
_PRC = PRC


class MFN_M04_MF_CDM(HL7Group):
    """HL7 v2 MFN_M04.MF_CDM group.

    Attributes:
        MFE (MFE): Master File Entry, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        CDM (CDM): Charge Description Master, required
        PRC (Optional[List[PRC]]): Pricing, optional
    """

    group_name = 'MFN_M04.MF_CDM'
    version = '2.8.1'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('NTE', _NTE, 2, 0, None, 'segment'),
        Member('CDM', _CDM, 3, 1, 1, 'segment'),
        Member('PRC', _PRC, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('NTE', _NTE, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 1, 1, member=Member('CDM', _CDM, 3, 1, 1, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('NTE', _NTE, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('PRC', _PRC, 5, 0, None, 'segment')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    CDM: _CDM = Field(
        title="CDM",
        description="Charge Description Master",
    )

    PRC: Optional[List[_PRC]] = Field(
        default=None,
        title="PRC",
        description="Pricing",
    )

    model_config = ConfigDict(populate_by_name=True)
