"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.3.1
Class: CSU_C09.STUDY_PHARM
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from ..segments.ORC import ORC

from .CSU_C09_RX_ADMIN import CSU_C09_RX_ADMIN

_CSU_C09_RX_ADMIN = CSU_C09_RX_ADMIN
_ORC = ORC


class CSU_C09_STUDY_PHARM(HL7Group):
    """HL7 v2 CSU_C09.STUDY_PHARM group.

    Attributes:
        ORC (Optional[ORC]): ORC - common order segment, optional
        RX_ADMIN (List[CSU_C09_RX_ADMIN]): required
    """

    group_name = 'CSU_C09.STUDY_PHARM'
    version = '2.3.1'
    declared_members = (
        Member('ORC', _ORC, 1, 0, 1, 'segment'),
        Member('RX_ADMIN', _CSU_C09_RX_ADMIN, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('ORC', _ORC, 1, 0, 1, 'segment')),
            Particle('member', (1, 2), 1, None, member=Member('RX_ADMIN', _CSU_C09_RX_ADMIN, 2, 1, None, 'group')),
        )),
    )

    ORC: Optional[_ORC] = Field(
        default=None,
        title="ORC",
        description="ORC - common order segment",
    )

    RX_ADMIN: List[_CSU_C09_RX_ADMIN] = Field(
        min_length=1,
        title="RX_ADMIN",
    )

    model_config = ConfigDict(populate_by_name=True)
