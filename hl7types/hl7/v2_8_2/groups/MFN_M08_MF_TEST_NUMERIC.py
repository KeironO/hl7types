"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: MFN_M08.MF_TEST_NUMERIC
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.MFE import MFE
from ..segments.OM1 import OM1
from ..segments.OM2 import OM2
from ..segments.OM3 import OM3
from ..segments.OM4 import OM4
from ..segments.OMC import OMC
from ..segments.PRT import PRT

_MFE = MFE
_OM1 = OM1
_OM2 = OM2
_OM3 = OM3
_OM4 = OM4
_OMC = OMC
_PRT = PRT


class MFN_M08_MF_TEST_NUMERIC(HL7Group):
    """HL7 v2 MFN_M08.MF_TEST_NUMERIC group.

    Attributes:
        MFE (MFE): Master File Entry, required
        OM1 (OM1): General Segment, required
        OMC (Optional[List[OMC]]): Supporting Clinical Information, optional
        PRT (Optional[List[PRT]]): Participation Information, optional
        OM2 (Optional[OM2]): Numeric Observation, optional
        OM3 (Optional[OM3]): Categorical Service/Test/Observation, optional
        OM4 (Optional[List[OM4]]): Observations that Require Specimens, optional
    """

    group_name = 'MFN_M08.MF_TEST_NUMERIC'
    version = '2.8.2'
    declared_members = (
        Member('MFE', _MFE, 1, 1, 1, 'segment'),
        Member('OM1', _OM1, 2, 1, 1, 'segment'),
        Member('OMC', _OMC, 3, 0, None, 'segment'),
        Member('PRT', _PRT, 4, 0, None, 'segment'),
        Member('OM2', _OM2, 5, 0, 1, 'segment'),
        Member('OM3', _OM3, 6, 0, 1, 'segment'),
        Member('OM4', _OM4, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MFE', _MFE, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OM1', _OM1, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('OMC', _OMC, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('PRT', _PRT, 4, 0, None, 'segment')),
            Particle('member', (1, 5), 0, 1, member=Member('OM2', _OM2, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 0, 1, member=Member('OM3', _OM3, 6, 0, 1, 'segment')),
            Particle('member', (1, 7), 0, None, member=Member('OM4', _OM4, 7, 0, None, 'segment')),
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

    OM2: Optional[_OM2] = Field(
        default=None,
        title="OM2",
        description="Numeric Observation",
    )

    OM3: Optional[_OM3] = Field(
        default=None,
        title="OM3",
        description="Categorical Service/Test/Observation",
    )

    OM4: Optional[List[_OM4]] = Field(
        default=None,
        title="OM4",
        description="Observations that Require Specimens",
    )

    model_config = ConfigDict(populate_by_name=True)
