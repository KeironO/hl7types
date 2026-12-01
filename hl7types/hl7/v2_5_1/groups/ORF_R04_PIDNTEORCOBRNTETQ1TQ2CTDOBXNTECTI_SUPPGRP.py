"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: ORF_R04.PIDNTEORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP import ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP
from .ORF_R04_PIDNTE_SUPPGRP import ORF_R04_PIDNTE_SUPPGRP

_ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP = ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP
_ORF_R04_PIDNTE_SUPPGRP = ORF_R04_PIDNTE_SUPPGRP


class ORF_R04_PIDNTEORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP(HL7Group):
    """HL7 v2 ORF_R04.PIDNTEORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP group.

    Attributes:
        PIDNTE_SUPPGRP (Optional[ORF_R04_PIDNTE_SUPPGRP]): optional
        ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP (List[ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP]): required
    """

    group_name = 'ORF_R04.PIDNTEORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP'
    version = '2.5.1'
    declared_members = (
        Member('PIDNTE_SUPPGRP', _ORF_R04_PIDNTE_SUPPGRP, 1, 0, 1, 'group'),
        Member('ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP', _ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('PIDNTE_SUPPGRP', _ORF_R04_PIDNTE_SUPPGRP, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP', _ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP, 2, 1, None, 'group')),
        )),
    )

    PIDNTE_SUPPGRP: Optional[_ORF_R04_PIDNTE_SUPPGRP] = Field(
        default=None,
        title="PIDNTE_SUPPGRP",
    )

    ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP: List[_ORF_R04_ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP] = Field(
        min_length=1,
        title="ORCOBRNTETQ1TQ2CTDOBXNTECTI_SUPPGRP",
    )

    model_config = ConfigDict(populate_by_name=True)
