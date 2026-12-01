"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.5.1
Class: CSU_C09.ORCRXARXR_SUPPGRP
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .CSU_C09_RXARXR_SUPPGRP import CSU_C09_RXARXR_SUPPGRP

_CSU_C09_RXARXR_SUPPGRP = CSU_C09_RXARXR_SUPPGRP
_ORC = ORC


class CSU_C09_ORCRXARXR_SUPPGRP(HL7Group):
    """HL7 v2 CSU_C09.ORCRXARXR_SUPPGRP group.

    Attributes:
        ORC (Optional[ORC]): Common Order, optional
        RXARXR_SUPPGRP (List[CSU_C09_RXARXR_SUPPGRP]): required
    """

    group_name = 'CSU_C09.ORCRXARXR_SUPPGRP'
    version = '2.5.1'
    declared_members = (
        Member('ORC', _ORC, 1, 0, 1, 'segment'),
        Member('RXARXR_SUPPGRP', _CSU_C09_RXARXR_SUPPGRP, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('ORC', _ORC, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RXARXR_SUPPGRP', _CSU_C09_RXARXR_SUPPGRP, 2, 1, None, 'group')),
        )),
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="Common Order",
    )

    RXARXR_SUPPGRP: List[_CSU_C09_RXARXR_SUPPGRP] = Field(
        min_length=1,
        title="RXARXR_SUPPGRP",
    )

    model_config = ConfigDict(populate_by_name=True)
