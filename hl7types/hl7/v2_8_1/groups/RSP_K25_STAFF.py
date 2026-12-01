"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.1
Class: RSP_K25.STAFF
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
from ..segments.NK1 import NK1
from ..segments.ORG import ORG
from ..segments.PRA import PRA
from ..segments.PRT import PRT
from ..segments.ROL import ROL
from ..segments.STF import STF

_AFF = AFF
_CER = CER
_EDU = EDU
_LAN = LAN
_NK1 = NK1
_ORG = ORG
_PRA = PRA
_PRT = PRT
_ROL = ROL
_STF = STF


class RSP_K25_STAFF(HL7Group):
    """HL7 v2 RSP_K25.STAFF group.

    Attributes:
        STF (STF): Staff Identification, required
        PRA (Optional[List[PRA]]): Practitioner Detail, optional
        ORG (Optional[List[ORG]]): Practitioner Organization Unit, optional
        AFF (Optional[List[AFF]]): Professional Affiliation, optional
        LAN (Optional[List[LAN]]): Language Detail, optional
        EDU (Optional[List[EDU]]): Educational Detail, optional
        CER (Optional[List[CER]]): Certificate Detail, optional
        NK1 (Optional[List[NK1]]): Next of Kin / Associated Parties, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        ROL (Optional[List[ROL]]): Role, optional
    """

    group_name = 'RSP_K25.STAFF'
    version = '2.8.1'
    declared_members = (
        Member('STF', _STF, 1, 1, 1, 'segment'),
        Member('PRA', _PRA, 2, 0, None, 'segment'),
        Member('ORG', _ORG, 3, 0, None, 'segment'),
        Member('AFF', _AFF, 4, 0, None, 'segment'),
        Member('LAN', _LAN, 5, 0, None, 'segment'),
        Member('EDU', _EDU, 6, 0, None, 'segment'),
        Member('CER', _CER, 7, 0, None, 'segment'),
        Member('NK1', _NK1, 8, 0, None, 'segment'),
        Member('PRT', _PRT, 9, 0, None, 'segment'),
        Member('ROL', _ROL, 10, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('STF', _STF, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('PRA', _PRA, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('ORG', _ORG, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('AFF', _AFF, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, None, member=Member('LAN', _LAN, 5, 0, None, 'segment')),
            Particle('member', (1, 6), 0, None, member=Member('EDU', _EDU, 6, 0, None, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('CER', _CER, 7, 0, None, 'segment')),
            Particle('member', (1, 8), 0, None, member=Member('NK1', _NK1, 8, 0, None, 'segment')),
            Particle('member', (1, 9), 0, None, member=Member('PRT', _PRT, 9, 0, None, 'segment')),
            Particle('member', (1, 10), 0, None, member=Member('ROL', _ROL, 10, 0, None, 'segment')),
        )),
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
        description="Practitioner Organization Unit",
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

    NK1: Optional[List[_NK1]] = Field(
        default=None,
        title="NK1",
        description="Next of Kin / Associated Parties",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    ROL: Optional[List[_ROL]] = Field(
        default=None,
        title="ROL",
        description="Role",
    )

    model_config = ConfigDict(populate_by_name=True)
