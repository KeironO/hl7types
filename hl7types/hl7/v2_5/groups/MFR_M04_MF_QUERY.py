"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5
Class: MFR_M04.MF_QUERY
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CDM import CDM
from ..segments.LCH import LCH
from ..segments.MFE import MFE
from ..segments.PRC import PRC

_CDM = CDM
_LCH = LCH
_MFE = MFE
_PRC = PRC


class MFR_M04_MF_QUERY(HL7Group):
    """HL7 v2 MFR_M04.MF_QUERY group.

    Attributes:
        MFE (MFE): Master File Entry, required
        CDM (CDM): Charge Description Master, required
        LCH (Optional[List[LCH]]): Location Characteristic, optional
        PRC (Optional[List[PRC]]): Pricing, optional
    """

    group_name = 'MFR_M04.MF_QUERY'
    version = '2.5'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('CDM', _CDM, 2, 1, 1, 'segment'),
        Member('LCH', _LCH, 3, 0, None, 'segment'),
        Member('PRC', _PRC, 4, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('CDM', _CDM, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('LCH', _LCH, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PRC', _PRC, 4, 0, None, 'segment')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    CDM: _CDM = Field(
        title="CDM",
        description="Charge Description Master",
    )

    LCH: Optional[List[_LCH]] = Field(
        default=None,
        title="LCH",
        description="Location Characteristic",
    )

    PRC: Optional[List[_PRC]] = Field(
        default=None,
        title="PRC",
        description="Pricing",
    )

    model_config = ConfigDict(populate_by_name=True)
