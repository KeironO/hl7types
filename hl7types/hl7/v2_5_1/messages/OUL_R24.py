"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: OUL_R24
Type: Message
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Message, Member, Particle

from ..segments.DSC import DSC
from ..segments.MSH import MSH
from ..segments.NTE import NTE
from ..segments.SFT import SFT

from ..groups.OUL_R24_ORDER import OUL_R24_ORDER
from ..groups.OUL_R24_PIDPD1NTE_SUPPGRP import OUL_R24_PIDPD1NTE_SUPPGRP
from ..groups.OUL_R24_PV1PV2_SUPPGRP import OUL_R24_PV1PV2_SUPPGRP

_DSC = DSC
_MSH = MSH
_NTE = NTE
_OUL_R24_ORDER = OUL_R24_ORDER
_OUL_R24_PIDPD1NTE_SUPPGRP = OUL_R24_PIDPD1NTE_SUPPGRP
_OUL_R24_PV1PV2_SUPPGRP = OUL_R24_PV1PV2_SUPPGRP
_SFT = SFT


class OUL_R24(HL7Message):
    """OUL - Unsolicited Order Oriented Observation Message (S7.3.2).

    Attributes:
        MSH (MSH): Message Header, required
        SFT (Optional[List[SFT]]): Software Segment, optional
        NTE (Optional[NTE]): Notes and Comments, optional
        PIDPD1NTE_SUPPGRP (Optional[OUL_R24_PIDPD1NTE_SUPPGRP]): optional
        PV1PV2_SUPPGRP (Optional[OUL_R24_PV1PV2_SUPPGRP]): optional
        ORDER (List[OUL_R24_ORDER]): required
        DSC (Optional[DSC]): Continuation Pointer, optional
    """

    structure_id = 'OUL_R24'
    version = '2.5.1'
    declared_members = (
        Member('MSH', _MSH, 1, 1, 1, 'segment'),
        Member('SFT', _SFT, 2, 0, None, 'segment'),
        Member('NTE', _NTE, 3, 0, 1, 'segment'),
        Member('PIDPD1NTE_SUPPGRP', _OUL_R24_PIDPD1NTE_SUPPGRP, 4, 0, 1, 'group'),
        Member('PV1PV2_SUPPGRP', _OUL_R24_PV1PV2_SUPPGRP, 5, 0, 1, 'group'),
        Member('ORDER', _OUL_R24_ORDER, 6, 1, None, 'group'),
        Member('DSC', _DSC, 7, 0, 1, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 1, 1, member=Member('MSH', _MSH, 1, 1, 1, 'segment')),
            Particle('member', (1, 2), 0, None, member=Member('SFT', _SFT, 2, 0, None, 'segment')),
            Particle('member', (1, 3), 0, 1, member=Member('NTE', _NTE, 3, 0, 1, 'segment')),
            Particle('member', (1, 4), 0, 1, member=Member('PIDPD1NTE_SUPPGRP', _OUL_R24_PIDPD1NTE_SUPPGRP, 4, 0, 1, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('PV1PV2_SUPPGRP', _OUL_R24_PV1PV2_SUPPGRP, 5, 0, 1, 'group')),
            Particle('member', (1, 6), 1, None, member=Member('ORDER', _OUL_R24_ORDER, 6, 1, None, 'group')),
            Particle('member', (1, 7), 0, 1, member=Member('DSC', _DSC, 7, 0, 1, 'segment')),
        )),
    )

    MSH: _MSH = Field(
        title="MSH",
        description="Message Header",
    )

    SFT: Optional[List[_SFT]] = Field(
        default=None,
        title="SFT",
        description="Software Segment",
    )

    NTE: Optional[_NTE] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    PIDPD1NTE_SUPPGRP: Optional[_OUL_R24_PIDPD1NTE_SUPPGRP] = Field(
        default=None,
        title="PIDPD1NTE_SUPPGRP",
    )

    PV1PV2_SUPPGRP: Optional[_OUL_R24_PV1PV2_SUPPGRP] = Field(
        default=None,
        title="PV1PV2_SUPPGRP",
    )

    ORDER: List[_OUL_R24_ORDER] = Field(
        min_length=1,
        title="ORDER",
    )

    DSC: Optional[_DSC] = Field(
        default=None,
        title="DSC",
        description="Continuation Pointer",
    )

    model_config = ConfigDict(populate_by_name=True)
