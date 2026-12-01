"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MFN_M11.MF_TEST_CALCULATED
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE
from ..segments.OM1 import OM1
from ..segments.OMC import OMC
from ..segments.PRT import PRT

from .MFN_M11_MF_TEST_CALC_DETAIL import MFN_M11_MF_TEST_CALC_DETAIL

_MFE = MFE
_MFN_M11_MF_TEST_CALC_DETAIL = MFN_M11_MF_TEST_CALC_DETAIL
_OM1 = OM1
_OMC = OMC
_PRT = PRT


class MFN_M11_MF_TEST_CALCULATED(HL7Group):
    """HL7 v2 MFN_M11.MF_TEST_CALCULATED group.

    Attributes:
        MFE (MFE): Master File Entry, required
        OM1 (OM1): General Segment, required
        OMC (Optional[List[OMC]]): Supporting Clinical Information, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        MF_TEST_CALC_DETAIL (Optional[MFN_M11_MF_TEST_CALC_DETAIL]): optional
    """

    group_name = 'MFN_M11.MF_TEST_CALCULATED'
    version = '2.8.2'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('OM1', _OM1, 2, 1, 1, 'segment'),
        Member('OMC', _OMC, 3, 0, None, 'segment'),
        Member('PRT', _PRT, 4, 0, None, 'segment'),
        Member('MF_TEST_CALC_DETAIL', _MFN_M11_MF_TEST_CALC_DETAIL, 5, 0, 1, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OM1', _OM1, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('OMC', _OMC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PRT', _PRT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('MF_TEST_CALC_DETAIL', _MFN_M11_MF_TEST_CALC_DETAIL, 5, 0, 1, 'group')),
        )),
    )

    MFE: _MFE = Field(
        title="MFE",
        description="Master File Entry",
    )

    OM1: _OM1 = Field(
        title="OM1",
        description="General Segment",
    )

    OMC: Optional[List[_OMC]] = Field(
        default=None,
        title="OMC",
        description="Supporting Clinical Information",
    )

    PRT: Optional[List[_PRT]] = Field(
        default=None,
        title="PRT",
        description="Participation Information",
    )

    MF_TEST_CALC_DETAIL: Optional[_MFN_M11_MF_TEST_CALC_DETAIL] = Field(
        default=None,
        title="MF_TEST_CALC_DETAIL",
    )

    model_config = ConfigDict(populate_by_name=True)
