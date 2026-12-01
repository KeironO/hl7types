"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.7.1
Class: MFN_M02.MF_STAFF
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.AFF import AFF
from ..segments.CER import CER
from ..segments.EDU import EDU
from ..segments.LAN import LAN
from ..segments.MFE import MFE
from ..segments.NTE import NTE
from ..segments.ORG import ORG
from ..segments.PRA import PRA
from ..segments.STF import STF

_AFF = AFF
_CER = CER
_EDU = EDU
_LAN = LAN
_MFE = MFE
_NTE = NTE
_ORG = ORG
_PRA = PRA
_STF = STF


class MFN_M02_MF_STAFF(HL7Group):
    """HL7 v2 MFN_M02.MF_STAFF group.

    Attributes:
        MFE (MFE): Master File Entry, required
        STF (STF): Staff Identification, required
        PRA (Optional[List[PRA]]): Practitioner Detail, optional
        ORG (Optional[List[ORG]]): Practitioner Organization Unit s, optional
        AFF (Optional[List[AFF]]): Professional Affiliation, optional
        LAN (Optional[List[LAN]]): Language Detail, optional
        EDU (Optional[List[EDU]]): Educational Detail, optional
        CER (Optional[List[CER]]): Certificate Detail, optional
        NTE (Optional[List[NTE]]): Notes and Comments, optional
    """

    group_name = 'MFN_M02.MF_STAFF'
    version = '2.7.1'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('STF', _STF, 2, 1, 1, 'segment'),
        Member('PRA', _PRA, 3, 0, None, 'segment'),
        Member('ORG', _ORG, 4, 0, None, 'segment'),
        Member('AFF', _AFF, 5, 0, None, 'segment'),
        Member('LAN', _LAN, 6, 0, None, 'segment'),
        Member('EDU', _EDU, 7, 0, None, 'segment'),
        Member('CER', _CER, 8, 0, None, 'segment'),
        Member('NTE', _NTE, 9, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('STF', _STF, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('PRA', _PRA, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('ORG', _ORG, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('AFF', _AFF, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('LAN', _LAN, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('EDU', _EDU, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('CER', _CER, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('NTE', _NTE, 9, 0, None, 'segment')),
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

    PRA: Optional[List[_PRA]] = Field(
        default=None,
        title="PRA",
        description="Practitioner Detail",
    )

    ORG: Optional[List[_ORG]] = Field(
        default=None,
        title="ORG",
        description="Practitioner Organization Unit s",
    )

    AFF: Optional[List[_AFF]] = Field(
        default=None,
        title="AFF",
        description="Professional Affiliation",
    )

    LAN: Optional[List[_LAN]] = Field(
        default=None,
        title="LAN",
        description="Language Detail",
    )

    EDU: Optional[List[_EDU]] = Field(
        default=None,
        title="EDU",
        description="Educational Detail",
    )

    CER: Optional[List[_CER]] = Field(
        default=None,
        title="CER",
        description="Certificate Detail",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    model_config = ConfigDict(populate_by_name=True)
