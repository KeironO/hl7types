"""
Profile: urn:hl7-org:v2xml
Release: v2
Version: 2.8.2
Class: CSU_C09.STUDY_PHARM
Type: Group
"""
from __future__ import annotations

from typing import Optional, List
from pydantic import ConfigDict, Field
from hl7types.hl7 import HL7Group, Member, Particle

from .CSU_C09_COMMON_ORDER import CSU_C09_COMMON_ORDER
from .CSU_C09_RX_ADMIN import CSU_C09_RX_ADMIN

_CSU_C09_COMMON_ORDER = CSU_C09_COMMON_ORDER
_CSU_C09_RX_ADMIN = CSU_C09_RX_ADMIN


class CSU_C09_STUDY_PHARM(HL7Group):
    """HL7 v2 CSU_C09.STUDY_PHARM group.

    Attributes:
        COMMON_ORDER (Optional[CSU_C09_COMMON_ORDER]): optional
        RX_ADMIN (List[CSU_C09_RX_ADMIN]): required
    """

    group_name = 'CSU_C09.STUDY_PHARM'
    version = '2.8.2'
    declared_members = (
        Member('COMMON_ORDER', _CSU_C09_COMMON_ORDER, 1, 0, 1, 'group'),
        Member('RX_ADMIN', _CSU_C09_RX_ADMIN, 2, 1, None, 'group'),
    )

    declared_structure = (
        Particle('sequence', (1,), 1, 1, children=(
            Particle('member', (1, 1), 0, 1, member=Member('COMMON_ORDER', _CSU_C09_COMMON_ORDER, 1, 0, 1, 'group')),
            Particle('member', (1, 2), 1, None, member=Member('RX_ADMIN', _CSU_C09_RX_ADMIN, 2, 1, None, 'group')),
        )),
    )

    COMMON_ORDER: Optional[_CSU_C09_COMMON_ORDER] = Field(
        default=None,
        title="COMMON_ORDER",
    )

    RX_ADMIN: List[_CSU_C09_RX_ADMIN] = Field(
        min_length=1,
        title="RX_ADMIN",
    )

    model_config = ConfigDict(populate_by_name=True)
