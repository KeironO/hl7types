"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORF_R04.ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.CTD import CTD
from ..segments.CTI import CTI
from ..segments.NTE import NTE
from ..segments.OBR import OBR
from ..segments.ORC import ORC

from .ORF_R04_OBXNTE_SUPPGRP import ORF_R04_OBXNTE_SUPPGRP
from .ORF_R04_TQ1TQ2_SUPPGRP import ORF_R04_TQ1TQ2_SUPPGRP

_CTD = CTD
_CTI = CTI
_NTE = NTE
_OBR = OBR
_ORC = ORC
_ORF_R04_OBXNTE_SUPPGRP = ORF_R04_OBXNTE_SUPPGRP
_ORF_R04_TQ1TQ2_SUPPGRP = ORF_R04_TQ1TQ2_SUPPGRP


class ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP(HL7Group):
    """HL7 v2 ORF_R04.ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP group.

    Attributes:
        ORC (Optional[ORC]): Common Order, optional
        OBR (OBR): Observation Request, required
        NTE (Optional[List[NTE]]): Notes and Comments, optional
        TQ1TQ2_SUPPGRP (Optional[List[ORF_R04_TQ1TQ2_SUPPGRP]]): optional
        CTD (Optional[CTD]): Contact Data, optional
        OBXNTE_SUPPGRP (List[ORF_R04_OBXNTE_SUPPGRP]): required
        CTI (Optional[List[CTI]]): Clinical Trial Identification, optional
    """

    group_name = 'ORF_R04.ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP'
    version = '2.5.1'
    declared_members = (
        Member('ORC', _ORC, 1, 0, 1, 'segment'),
        Member('OBR', _OBR, 2, 1, 1, 'segment'),
        Member('NTE', _NTE, 3, 0, None, 'segment'),
        Member('TQ1TQ2_SUPPGRP', _ORF_R04_TQ1TQ2_SUPPGRP, 4, 0, None, 'group'),
        Member('CTD', _CTD, 5, 0, 1, 'segment'),
        Member('OBXNTE_SUPPGRP', _ORF_R04_OBXNTE_SUPPGRP, 6, 1, None, 'group'),
        Member('CTI', _CTI, 7, 0, None, 'segment'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('ORC', _ORC, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, 1, member=Member('OBR', _OBR, 2, 1, 1, 'segment')),
            Particle('member', (1, 3), 0, None, member=Member('NTE', _NTE, 3, 0, None, 'segment')),
            Particle('member', (1, 4), 0, None, member=Member('TQ1TQ2_SUPPGRP', _ORF_R04_TQ1TQ2_SUPPGRP, 4, 0, None, 'group')),
            Particle('member', (1, 5), 0, 1, member=Member('CTD', _CTD, 5, 0, 1, 'segment')),
            Particle('member', (1, 6), 1, None, member=Member('OBXNTE_SUPPGRP', _ORF_R04_OBXNTE_SUPPGRP, 6, 1, None, 'group')),
            Particle('member', (1, 7), 0, None, member=Member('CTI', _CTI, 7, 0, None, 'segment')),
        )),
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="Common Order",
    )

    OBR: _OBR = Field(
        title="OBR",
        description="Observation Request",
    )

    NTE: Optional[List[_NTE]] = Field(
        default=None,
        title="NTE",
        description="Notes and Comments",
    )

    TQ1TQ2_SUPPGRP: Optional[List[_ORF_R04_TQ1TQ2_SUPPGRP]] = Field(
        default=None,
        title="TQ1TQ2_SUPPGRP",
    )

    CTD: Optional[_CTD] = Field(
        default=None,
        title="CTD",
        description="Contact Data",
    )

    OBXNTE_SUPPGRP: List[_ORF_R04_OBXNTE_SUPPGRP] = Field(
        min_length=1,
        title="OBXNTE_SUPPGRP",
    )

    CTI: Optional[List[_CTI]] = Field(
        default=None,
        title="CTI",
        description="Clinical Trial Identification",
    )

    model_config = ConfigDict(populate_by_name=True)
