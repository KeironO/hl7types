"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.4
Class: MFN_M02.MF_STAFF
Type: Group
"""
from __future__ import annotations

from typing import Optional
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE
from ..segments.ORG import ORG
from ..segments.PRA import PRA
from ..segments.STF import STF

_MFE = MFE
_ORG = ORG
_PRA = PRA
_STF = STF


class MFN_M02_MF_STAFF(HL7Group):
    """HL7 v2 MFN_M02.MF_STAFF group.

    Attributes:
        MFE (MFE): Master File Entry, required
        STF (STF): Staff Identification, required
        PRA (Optional[PRA]): Practitioner Detail, optional
        ORG (Optional[ORG]): Practitioner Organization Unit, optional
    """

    group_name = 'MFN_M02.MF_STAFF'
    version = '2.4'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('STF', _STF, 2, 1, 1, 'segment'),
        Member('PRA', _PRA, 3, 0, 1, 'segment'),
        Member('ORG', _ORG, 4, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('STF', _STF, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('PRA', _PRA, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('ORG', _ORG, 4, 0, 1, 'segment')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    STF: _STF = Field(
        title="STF",
        description="Staff Identification",
    )

    PRA: Optional[_PRA] = Field(
        default=None,
        title="PRA",
        description="Practitioner Detail",
    )

    ORG: Optional[_ORG] = Field(
        default=None,
        title="ORG",
        description="Practitioner Organization Unit",
    )

    model_config = ConfigDict(populate_by_name=True)
