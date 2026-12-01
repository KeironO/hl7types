"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: MFN_M17.MF_DRG
Type: Group
"""
from __future__ import annotations

from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.DMI import DMI
from ..segments.MFE import MFE

_DMI = DMI
_MFE = MFE


class MFN_M17_MF_DRG(HL7Group):
    """HL7 v2 MFN_M17.MF_DRG group.

    Attributes:
        MFE (MFE): Master File Entry, required
        DMI (DMI): DRG Master File Information, required
    """

    group_name = 'MFN_M17.MF_DRG'
    version = '2.8.1'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('DMI', _DMI, 2, 1, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('DMI', _DMI, 2, 1, 1, 'segment')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    DMI: _DMI = Field(
        title="DMI",
        description="DRG Master File Information",
    )

    model_config = ConfigDict(populate_by_name=True)
